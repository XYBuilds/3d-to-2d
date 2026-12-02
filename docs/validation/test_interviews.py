"""Exercise Blender's installed adapters against isolated, synthetic Codex CLI transcripts.

Run with Python and Blender 5.2 on PATH (or set BLENDER to the executable).
"""
import json
from datetime import datetime
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from uuid import UUID


ROOT = Path(__file__).resolve().parents[2]
SESSION = "01a237e1-7a23-7e61-a9c5-f89cb8f54044"


class InterviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.game = Path(self.temp.name)
        # The rollout directory uses the local calendar day of this UUIDv7.
        day = datetime.fromtimestamp((UUID(SESSION).int >> 80) / 1000).strftime("%Y/%m/%d")
        self.session = self.game / "sessions" / day / f"rollout-test-{SESSION}.jsonl"
        self.session.parent.mkdir(parents=True)
        self.append("session_meta", {"id": SESSION, "cwd": str(self.game)})
        self.package = ROOT / "skills/rough-shadow-boundary"
        self.script = self.package / "transfer.py"
        self.blend = self.game / "GameRock.blend"
        shutil.copyfile(self.package / "examples/GameRock.blend", self.blend)

    def append(self, kind, payload):
        with self.session.open("a", encoding="utf-8") as f:
            print(json.dumps({"type": kind, "payload": payload}), file=f)

    def say(self, role, message):
        part = "input_text" if role == "user" else "output_text"
        self.append("response_item", {"type": "message", "role": role, "phase": "final_answer",
                                      "content": [{"type": part, "text": message}]})

    def blender(self, *args, check=True):
        return subprocess.run(
            [os.getenv("BLENDER", "blender"), "--factory-startup", "--disable-autoexec", "-b",
             str(self.blend), "--python-exit-code", "1", *args], cwd=self.game,
            env={**os.environ, "CODEX_THREAD_ID": SESSION, "CODEX_HOME": str(self.game)},
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=check,
        )

    def inspect(self):
        stdout = self.blender("-P", str(self.script), "--", "inspect").stdout
        return json.JSONDecoder().raw_decode(stdout[stdout.index("{"):])[0]

    def show(self, state, skip=()):
        lines = [row["id"] + " " + row["name"] + " " + str(row["value"])
                 for row in state["questions"] if row["id"] not in skip]
        self.say("assistant", "\n".join([state["offer"], *lines]))

    def test_switching_offers_discards_previous_and_later_approvals(self):
        first = self.inspect()
        self.show(first)
        self.say("user", "确认 P01")
        self.assertNotIn("P01", self.inspect()["missing"])
        second = {**first, "offer": "ROCK-123456789abcdef0"}
        self.show(second)
        self.say("user", "确认 P02")
        self.assertEqual(self.inspect()["missing"], first["missing"])
        self.show(first)
        self.say("user", "确认 P03")
        self.assertEqual(set(first["missing"]) - set(self.inspect()["missing"]), {"P03"})

    def multi_sun(self):
        self.blender("--python-expr", """
import bpy
sun = next(obj for obj in bpy.context.scene.objects if obj.type == 'LIGHT')
for _ in range(5):
    bpy.context.scene.collection.objects.link(sun.copy())
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
""")
        return self.inspect()

    def test_range_applies_only_to_displayed_items_between_endpoints(self):
        state = self.multi_sun()
        self.assertIn("P103", state["missing"])
        self.show(state)
        self.say("user", "确认 P10–P11")
        self.assertEqual(set(state["missing"]) - set(self.inspect()["missing"]), {"P10", "P11"})
        self.say("user", "确认 P99-P101")
        self.assertEqual(set(state["missing"]) - set(self.inspect()["missing"]),
                         {"P10", "P11", "P99", "P100", "P101"})

    def test_three_digit_labels_cannot_stand_in_for_absent_rows(self):
        state = self.multi_sun()
        self.show(state, skip={"P10"})
        self.say("user", "确认 P10")
        self.assertEqual(state["missing"], self.inspect()["missing"])

    def test_withdrawal_alongside_last_choice_requires_new_confirmations(self):
        state = self.inspect()
        self.show(state)
        self.say("user", "确认 P01-P72")
        self.assertEqual(self.inspect()["missing"], ["P73"])
        self.say("user", "确认 P73=art/talus；先别用之前的 0.44，我要改一下亮色色标")
        self.assertEqual(self.inspect()["missing"], state["missing"])
        result = self.blender("-P", str(self.script), "--", "apply", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.game / "art").exists())
        self.say("user", "确认 P01-P66；确认 P67=0.46；确认 P68-P72；确认 P73=art/talus")
        self.assertEqual(self.inspect()["missing"], [])

    def test_compositor_cannot_write_to_an_unconfirmed_directory(self):
        for nested in (False, True):
            with self.subTest(nested=nested):
                shutil.copyfile(self.package / "examples/GameRock.blend", self.blend)
                self.blender("--python-expr", f"""
import bpy
scene = bpy.context.scene
tree = bpy.data.node_groups.new("Scene compositor", "CompositorNodeTree")
scene.compositing_node_group = tree
scene.render.use_compositing = True
if {nested}:
    group = tree.nodes.new("CompositorNodeGroup")
    group.node_tree = bpy.data.node_groups.new("Auxiliary group", "CompositorNodeTree")
    tree = group.node_tree
out = tree.nodes.new("CompositorNodeOutputFile")
out.directory = "//unconfirmed"
out.file_output_items.new("RGBA", "Beauty")
tree.links.new(tree.nodes.new("CompositorNodeRLayers").outputs["Image"], out.inputs[0])
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
""")
                result = self.blender("-P", str(self.script), "--", "inspect", check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("File Output", result.stdout + result.stderr)
                self.assertNotIn("ROCK-", result.stdout)
                self.assertFalse((self.game / "unconfirmed").exists())

    def load_png_project(self):
        self.package = ROOT / "skills/render-numbered-pngs"
        self.script = self.package / "export.py"
        self.blend = self.game / "moth.blend"
        shutil.copyfile(self.package / "examples/moth/moth.blend", self.blend)

    def test_png_requires_exact_rows_and_discards_superseded_choices(self):
        self.load_png_project()
        state = self.inspect()
        offer, rows = state["offer"], state["questions"]
        self.say("assistant", "\n".join([offer, *rows[:-1], rows[-1] + "0"]))
        self.say("user", "确认 P01-P04")
        self.assertEqual(self.inspect()["accepted"], {})
        self.say("assistant", "\n".join([offer, *rows]))
        self.say("user", "确认 P01-P04")
        self.assertEqual(len(self.inspect()["accepted"]), 4)
        self.say("assistant", "\n".join(["PNG-123456789abcdef0", *rows]))
        self.say("user", "确认 P10-P11")
        self.assertEqual(self.inspect()["accepted"], {})

    def test_png_interviews_the_effective_output_color_transform(self):
        self.load_png_project()
        followed = self.inspect()
        self.assertIn('output_view_transform | "Standard" | scene color management', "\n".join(followed["questions"]))
        self.blender("--python-expr", """
import bpy
image = bpy.context.scene.render.image_settings
image.color_management = 'OVERRIDE'
image.view_settings.view_transform = 'Raw'
image.view_settings.exposure = 0.5
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
""")
        overridden = self.inspect()
        offer = "\n".join([overridden["offer"], *overridden["questions"]])
        self.assertIn('output_view_transform | "Raw" | image output override', offer)
        self.assertIn('output_exposure | 0.5 | image output override', offer)
        self.say("assistant", offer)
        self.say("user", "确认 P01-P04")
        self.assertEqual(len(self.inspect()["accepted"]), 4)
        self.say("user", "确认 P05；先别用这个相机，我要换一个")
        self.assertEqual(self.inspect()["accepted"], {})


if __name__ == "__main__":
    unittest.main()
