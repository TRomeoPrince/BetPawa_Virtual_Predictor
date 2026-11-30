"""Fixture-first display, Win Proof counters and account wallet regressions."""
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from backend import main

ROOT=Path(__file__).resolve().parents[1]
CLIENT=(ROOT/"frontend/client.html").read_text(encoding="utf-8")
SHELL=(ROOT/"frontend/bpv-stadium-dashboard.js").read_text(encoding="utf-8")

class CompactClientTests(unittest.TestCase):
    def test_fixtures_expand_to_show_market_specific_details(self):
        self.assertIn("fixtureMarketDisclosure",CLIENT)
        self.assertIn("head.setAttribute('aria-label','Show available markets for '",CLIENT)
        self.assertIn("const detail=document.createElement('div');detail.className='fixtureMarketDetail'",CLIENT)
        self.assertIn("byCategory.get(category).append(block)",CLIENT)
        self.assertIn("marketTitles[category]",CLIENT)
        self.assertIn("fixtureMarketTeamButton",CLIENT)
        self.assertIn("fixtureButton.addEventListener('click'",CLIENT)
        self.assertIn("Current win rate: ",CLIENT)
        self.assertIn("hasRate?rate.toFixed(1)+'%':'Unavailable'",CLIENT)
        self.assertIn("disclosure.append(detail);markets.append(disclosure)",CLIENT)
        self.assertIn("if(!category||category==='1x2')continue",CLIENT)
        self.assertIn("$('dcResearchSection').hidden=true",CLIENT)
        self.assertIn("link.href='/client/'+category",CLIENT)
        self.assertIn("block.append(disclosure)",CLIENT)

    def test_vip_market_family_labels_are_compact_and_detail_options_are_expanded_only(self):
        a=CLIENT.index("function displayModelRecommendations(data){")
        b=CLIENT.index("async function loadModelRecommendations()",a)
        source=CLIENT[a:b]
        self.assertIn("const marketTitles={btts:'BTTS',overs:'OVERS',unders:'UNDERS'}",source)
        self.assertIn("label.textContent=marketTitles[category]",source)
        self.assertIn("const byCategory=new Map()",source)
        self.assertIn("const tests=Number(pick.adaptive_season_training?.n||0)",source)
        self.assertIn("pick.current_season_win_rate_pct",source)
        self.assertIn("stat.textContent='Current win rate: '",source)
        self.assertIn("fixtureButton.addEventListener('click'",source)
        self.assertIn("disclosure.open=!disclosure.open",source)
        self.assertIn("byCategory.get(category).append(block)",source)
        self.assertEqual(source.count("actions.append(link"),1)
        self.assertNotIn("head.append(pick.expected)",source)

    def test_win_proofs_show_counts_without_thumbnail_or_remove_button(self):
        a=CLIENT.index("async function refreshMyWinProofs(){")
        b=CLIENT.index("$('winProofForm').addEventListener",a)
        func=CLIENT[a:b]
        self.assertIn("result.counts",func)
        self.assertIn("['Total submitted',counts.total]",func)
        self.assertNotIn("createElement('img')",func)
        self.assertNotIn("DELETE",func)
        self.assertIn("winProofSubmissionDetails",CLIENT)

    def test_wallet_is_real_and_in_account_menu(self):
        self.assertIn('accountLink("Predictor Coins Wallet","/client#referrals")',SHELL)
        self.assertIn('getJSON("/api/referrals/wallet")',SHELL)
        self.assertIn('walletAmount.textContent=Number.isFinite(amount)',SHELL)
        self.assertIn('walletLink.hidden=admin',SHELL)

    def test_anonymous_access_to_private_screenshot_counts_is_denied(self):
        with TestClient(main.app) as client:
            response=client.get("/api/win-proofs/mine")
            self.assertIn(response.status_code,(401,403))

if __name__=="__main__":
    unittest.main()
