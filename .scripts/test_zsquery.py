import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location("zsquery", Path(__file__).with_name("zsquery.py"))
zsquery = importlib.util.module_from_spec(spec)
with patch.dict(sys.modules, {"requests": types.ModuleType("requests")}):
    spec.loader.exec_module(zsquery)


class ZsqueryTests(unittest.TestCase):
    def test_count_and_missing_links_after_filtering(self):
        response = {
            "results": [
                {"semanticScore": 0.71, "title": "Included"},
                {"semanticScore": 0.7, "title": "Boundary", "links": None},
                {"semanticScore": 0.69, "title": "Excluded"},
            ]
        }
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            zsquery.format_response(response, 0.7)
        text = output.getvalue()
        self.assertIn("2 results", text)
        self.assertIn("Included", text)
        self.assertIn("Boundary", text)
        self.assertNotIn("Excluded", text)

    def test_no_results_pass_threshold(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            zsquery.format_response({"results": [{"semanticScore": 0.69}]}, 0.7)
        self.assertIn("0 results", output.getvalue())
        self.assertNotIn("Score ", output.getvalue())

    def test_raw_cli_prints_unfiltered_json(self):
        response = {"results": [{"semanticScore": 0.69, "title": "historia digital"}]}
        output = io.StringIO()
        with (
            patch.object(zsquery, "zotseek_query", return_value=response) as query,
            patch.object(sys, "argv", ["zsquery.py", "historia", "-r"]),
            contextlib.redirect_stdout(output),
        ):
            zsquery.main()
        self.assertTrue(query.call_args.kwargs["return_raw"])
        self.assertEqual(json.loads(output.getvalue()), response)


if __name__ == "__main__":
    unittest.main()
