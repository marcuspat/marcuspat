from datetime import datetime, timezone
import json
from pathlib import Path
import re
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import profile as p


def response(name="example", more=False, **changes):
    repo = dict(databaseId=1, nameWithOwner=f"{p.OWNER}/{name}", visibility="PUBLIC", isFork=False,
                primaryLanguage=None, defaultBranchRef=None, latestRelease=None,
                stargazerCount=2, forkCount=0)
    repo.update(changes)
    page = {"nodes": [repo], "pageInfo": {"hasNextPage": more, "endCursor": "next"}}
    return json.dumps({"data": {"repositoryOwner": {"repositories": page}}})


# Only these original demo recordings may be embedded alongside generated artwork.
RECORDINGS = [
    "marcuspat/marcuspat/main/demos/turbo-flow-demo.gif",
    "marcuspat/marcuspat/main/demos/turbo-flow-wizard-demo.gif",
    "adventurewave-labs/loopgen-rs/main/demo.gif",
    "marcuspat/marcuspat/main/demos/ancuria-demo.gif",
    "marcuspat/netrain/main/demo.gif",
    "marcuspat/Sentinel/main/demo.gif",
    "marcuspat/cargo-forge/main/demo.gif",
]


class ProfileTests(unittest.TestCase):
    @patch("subprocess.check_output")
    def test_pagination_and_empty_repo(self, gh):
        gh.side_effect = [response(more=True), response("second", databaseId=2)]
        rows = dict(p.repositories(p.OWNER, {"1": 0, "2": 7}))
        self.assertEqual([r["commits"] for r in rows.values()], [0, 7])
        self.assertIn("cursor=next", gh.call_args.args[0])
        gh.side_effect = [response(databaseId=9)]
        with self.assertRaises(KeyError):
            list(p.repositories(p.OWNER, {"1": 0}))

    def test_snapshot_contract(self):
        now = datetime(2026, 1, 1, tzinfo=timezone.utc)
        good = dict(as_of="2026-01-01T00:00:00Z", owner=p.OWNER, total=42, public={"1": 3})
        with patch.dict(p.os.environ, {}, clear=True):
            with self.assertRaises(KeyError):
                p.snapshot(now)
            p.os.environ["PROFILE_COMMITS_90D"] = json.dumps(good)
            self.assertEqual(p.snapshot(now), (now.date(), 42, {"1": 3}))
            for change in [dict(owner="other"), dict(total=-1), dict(total=True),
                           dict(as_of="2025-12-29T00:00:00Z"), dict(as_of="2026-01-02T00:00:00Z"),
                           dict(public={"1": -1}), dict(public={"project": 3}), dict(private={})]:
                p.os.environ["PROFILE_COMMITS_90D"] = json.dumps(dict(good, **change))
                with self.assertRaises(ValueError):
                    p.snapshot(now)

    @patch("subprocess.check_output")
    def test_no_partial_or_unexpected_data(self, gh):
        for invalid in (response(visibility="PRIVATE"), response(isFork=True),
                        response(nameWithOwner="other/project"), '{"errors":["fail"]}'):
            gh.return_value = invalid
            with self.assertRaises((ValueError, RuntimeError)):
                list(p.repositories(p.OWNER, {"1": 0}))

    @patch("subprocess.check_output")
    def test_escape_and_missing_release(self, gh):
        gh.return_value = response(latestRelease={"tagName": "<x>&", "isDraft": False})
        row = next(p.repositories(p.OWNER, {"1": 0}))[1]
        chart = p.panel("A & B", [row, dict(row, latestRelease=None)])
        ET.fromstring(chart)
        self.assertIn("&lt;x&gt;&amp;", chart)
        self.assertIn("—", chart)
        row["latestRelease"]["isDraft"] = True
        self.assertNotIn("&lt;x", p.panel("A", [row]))

    def test_still_preserves_group_and_viewbox_dimensions(self):
        source = ET.fromstring(
            '<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 600 100">'
            '<g><animateMotion path="M0 0 L10 10"/><text>Visible</text></g></svg>')
        with patch.object(ET, "parse", return_value=ET.ElementTree(source)):
            image, offset = p.diagram("test.svg")
        self.assertEqual(offset, 168)
        still = ET.fromstring(image).find('.//*[@class="still"]')
        self.assertIn("Visible", "".join(still.itertext()))
        self.assertFalse(any(n.get("visibility") == "hidden" for n in still.iter()))

    def test_portfolio_retains_each_original_animation(self):
        data = {
            p.PROFILE: {"nameWithOwner": p.PROFILE},
            "marcuspat/turbo-flow": {"stargazerCount": 27, "commits": 43},
            "adventurewave-labs/turbo-rig": {"stargazerCount": 9},
            "creandotumatrix-labs/.github": {},
        }
        cards = p.portfolio(data)
        expected = {
            "entry": "entry-points.svg",
            "pipeline": "verb-chain.svg",
            "sites": "ecosystem-sites.svg",
            "organizations": "organizations.svg",
        }
        self.assertEqual(set(cards), set(expected) | {"hire"})

        def motion(root):
            return [(e.tag, e.attrib) for e in root.iter() if e.tag.startswith(p.SVG + "animate")]

        for name, filename in expected.items():
            with self.subTest(card=name):
                original = motion(ET.parse(p.ART_DIR / filename))
                self.assertTrue(original)
                self.assertEqual(motion(ET.fromstring(cards[name])), original)
        self.assertIn("@marcuspat  ·  2 public repositories", cards["entry"])
        self.assertIn("Commits in 90 days  /  43", cards["pipeline"])
        self.assertIn("Turbo Flow  ·  27", cards["sites"])
        self.assertIn("Turbo Rig  ·  9", cards["sites"])
        self.assertIn("creandotumatrix-labs   1", cards["organizations"])
        del data["creandotumatrix-labs/.github"]
        with self.assertRaisesRegex(ValueError, "Incomplete public"):
            p.portfolio(data)

    def test_all_embeds_are_generated_or_recorded_demos(self):
        keys = {key for _, projects in p.PANELS.values() for key in projects}
        def mock_repos(owner, counts):
            for key in keys | {p.PROFILE, "creandotumatrix-labs/.github"}:
                if key.startswith(owner + "/"):
                    yield key, dict(nameWithOwner=key, stargazerCount=1, forkCount=0,
                                    commits=0, latestRelease=None, primaryLanguage=None)
        day = datetime(2026, 1, 1, tzinfo=timezone.utc).date()
        with patch.object(p, "repositories", mock_repos), patch.object(
                p, "snapshot", return_value=(day, 1234, {})):
            images = p.generate(datetime(2026, 1, 1, tzinfo=timezone.utc))
        self.assertIn(">1,234</text>", images["overview"])
        path = "profile/README.md" if p.PROFILE.endswith("/.github") else "README.md"
        readme = Path(path).read_text(encoding="utf-8")
        sources = re.findall(r"!\[[^\]]+\]\(([^)]+)\)", readme)
        self.assertEqual(readme.count("!["), len(sources))
        self.assertNotRegex(readme.lower(), r"<\s*(?:img|picture|source|svg)\b|shields\.io")
        prefix = f"https://raw.githubusercontent.com/{p.PROFILE}/profile-graphics/"
        generated = [prefix + k + ".svg?v=4" for k in images]
        demos = ["https://raw.githubusercontent.com/" + path for path in RECORDINGS]
        self.assertCountEqual(sources, generated + demos)
        self.assertIn("@keyframes tide", images["overview"])
        self.assertIn("<animateTransform", images["overview"])
        self.assertIn('class="still"', images["overview"])
        for slug, image in images.items():
            root = ET.fromstring(image)
            ids = [node.get("id") for node in root.iter() if node.get("id")]
            self.assertEqual(len(ids), len(set(ids)), slug)
            self.assertIn("prefers-reduced-motion", image, slug)
            if slug == "overview":
                self.assertIn("@keyframes tide", image)
            elif slug == "hire":
                self.assertIn("@keyframes sweep", image)
                self.assertIn("@marcuspat", image)
            elif slug == "reviews":
                # The original Packt illustration uses CSS instead of SMIL.
                source = ET.parse(p.ART_DIR / "packt-review-process.svg")
                css = source.findtext(p.SVG + "style")
                self.assertIn("@keyframes handoff", css)
                self.assertIn("animation: handoff", css)
                self.assertIn("prefers-reduced-motion: no-preference", css)
                self.assertEqual(root.findtext(".//" + p.SVG + "style"), css)
                self.assertIsNotNone(root.find('.//*[@class="pulse"]'))
            else:
                moving = root.find('.//*[@class="moving"]')
                still = root.find('.//*[@class="still"]')
                self.assertIsNotNone(moving, slug)
                self.assertIsNotNone(still, slug)
                self.assertIsNotNone(still.find(".//" + p.SVG + "text"), slug)
                self.assertIn(".moving{display:none} .still{display:inline}", image)
                self.assertTrue(any(e.tag.startswith(p.SVG + "animate") for e in moving.iter()))
                self.assertFalse(any(e.tag.startswith(p.SVG + "animate") for e in still.iter()))
                if slug in p.PANELS:
                    self.assertIn(p.PANELS[slug][1][0].split("/")[1], image)
            self.assertNotRegex(image, r"<(?:image|script|foreignObject)|href=|@import|url\([^#]")


if __name__ == "__main__":
    unittest.main()
