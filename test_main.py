import os
import runpy
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest.mock import patch

import requests


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.webhook = "https://example.invalid/webhook"
        self.meme = {"title": "Test", "url": "https://example.invalid/image"}
        self.output = StringIO()
        self.enterContext(patch.dict(os.environ, {"DISCORD_WEBHOOK": self.webhook}))
        self.get = self.enterContext(patch("requests.get"))
        self.post = self.enterContext(patch("requests.post"))
        self.get.return_value.status_code = 200
        self.get.return_value.json.return_value = self.meme
        self.post.return_value.status_code = 204

    def run_script(self):
        with redirect_stdout(self.output), redirect_stderr(self.output):
            runpy.run_module("main", run_name="__main__")

    def test_posts_one_embed_with_timeouts(self):
        self.run_script()
        self.get.assert_called_once()
        self.post.assert_called_once()
        self.assertGreater(self.get.call_args.kwargs["timeout"], 0)
        self.assertGreater(self.post.call_args.kwargs["timeout"], 0)
        self.assertFalse(self.post.call_args.kwargs["allow_redirects"])
        self.assertEqual(self.post.call_args.args, (self.webhook,))
        self.assertEqual(
            self.post.call_args.kwargs["json"],
            {"embeds": [{"title": "Test", "image": {"url": self.meme["url"]}}]},
        )

    def assert_failure(self):
        with self.assertRaises(SystemExit) as exit_context:
            self.run_script()
        self.assertEqual(exit_context.exception.code, 1)
        self.assertNotIn(self.webhook, self.output.getvalue())

    def test_feed_http_error_skips_delivery(self):
        self.get.return_value.status_code = 503
        self.assert_failure()
        self.post.assert_not_called()

    def test_invalid_json_skips_delivery(self):
        self.get.return_value.json.side_effect = ValueError("invalid JSON")
        self.assert_failure()
        self.post.assert_not_called()

    def test_missing_image_skips_delivery(self):
        self.get.return_value.json.return_value = {"title": "Test"}
        self.assert_failure()
        self.post.assert_not_called()

    def test_rejection_reports_status_without_body(self):
        self.post.return_value.status_code = 429
        self.post.return_value.text = self.webhook
        self.assert_failure()
        self.assertIn("429", self.output.getvalue())
        self.post.assert_called_once()

    def test_delivery_timeout_does_not_retry_or_log_url(self):
        self.post.side_effect = requests.Timeout(self.webhook)
        self.assert_failure()
        self.post.assert_called_once()
