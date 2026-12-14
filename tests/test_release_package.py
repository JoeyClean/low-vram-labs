import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ReleasePackageTests(unittest.TestCase):
    def test_workflows_are_private_path_free_and_have_expected_controls(self):
        for path in (ROOT / "workflows").rglob("*.json"):
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"(?i)([A-Z]:\\|ShortsFactory|credentials)")
            data = json.loads(text)
            if "document" in data:
                graph = data["document"]
                self.assertEqual(graph["127"]["inputs"]["unet_name"], "Sulphur3_10ErosMax_SingularityV2_TriPRISM_TurboFusion_realism_h3tiny17b_w4a8_mixed.safetensors")
                self.assertEqual(graph["148"]["inputs"]["clip_name"], "qwen3vl_4b_fp8_scaled.safetensors")
                self.assertEqual(graph["128"]["inputs"]["projection"], "mmh3-4b-ClipProj-v3.1.safetensors")
                self.assertEqual(graph["201"]["inputs"]["model_name"], "steppe_h3_video_259M_4step.safetensors")
                self.assertTrue(graph["202"]["inputs"]["spatial"])
                self.assertFalse(graph["202"]["inputs"]["temporal"])

    def test_recommended_and_experimental_step_counts(self):
        quality = json.loads((ROOT / "workflows/api/h3-tiny-steppe-quality-4x1.json").read_text())
        fast = json.loads((ROOT / "workflows/experimental/api/h3-tiny-steppe-fast-2x1.json").read_text())
        self.assertEqual(quality["metadata"]["h3_steps"], 4)
        self.assertEqual(quality["metadata"]["steppe_steps"], 1)
        self.assertEqual(fast["metadata"]["h3_steps"], 2)
        self.assertEqual(fast["metadata"]["steppe_steps"], 1)

    def test_graph_contains_required_edges_and_nodes(self):
        data = json.loads((ROOT / "workflows/api/h3-tiny-steppe-quality-4x1.json").read_text())
        graph = data["document"]
        required = {
            "UNETLoader", "CLIPLoader", "ClipProjApply",
            "MiniMaxH3ReferenceToVideo", "SamplerCustomAdvanced",
            "LTXVSeparateAVLatent", "SteppeLoadUpscaler",
            "SteppeUpscaleLatent", "VAEDecode", "VAEDecodeAudio",
            "CreateVideo", "SaveVideo",
        }
        self.assertTrue(required.issubset({node["class_type"] for node in graph.values()}))
        self.assertEqual(graph["202"]["inputs"]["latent"], ["200", 0])
        self.assertEqual(graph["200"]["inputs"]["av_latent"], ["125", 0])
        self.assertEqual(graph["202"]["inputs"]["upscaler"], ["201", 0])
        self.assertEqual(graph["122"]["inputs"]["samples"], ["202", 0])
        self.assertEqual(graph["130"]["inputs"]["images"], ["122", 0])
        self.assertEqual(graph["130"]["inputs"]["audio"], ["121", 0])

    def test_filter_rule_is_exactly_100_adaln_pairs(self):
        source = (ROOT / "tools/filter_acc8_lora.py").read_text()
        self.assertIn("range(50)", source)
        self.assertIn('"A", "B"', source)
        self.assertIn("adaln_proj.linear", source)


if __name__ == "__main__":
    unittest.main()
