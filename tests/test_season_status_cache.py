"""Season-status sharing: real verification timestamps and bounded provider calls."""
import unittest
from unittest.mock import patch

from backend import main


class SharedSeasonStatusTests(unittest.TestCase):
    def setUp(self):
        self.old=main._SEASON_STATUS_CACHE.copy()
        main._SEASON_STATUS_CACHE.update(expiry=0.0,payload=None)

    def tearDown(self):
        main._SEASON_STATUS_CACHE.update(self.old)

    def test_multiple_users_share_verified_provider_fetch_and_timestamp(self):
        verified={"status":"live","current_season":"139585","current_matchday":5,
                  "verified_at_utc":"2026-11-30T09:01:02+00:00",
                  "active_round":{"round_id":"md-5",
                                  "round_open_utc":"2026-11-30T09:00:00+00:00",
                                  "round_close_utc":"2026-11-30T09:05:00+00:00"}}
        with patch.object(main,"_require_account",return_value={"user_key":"user-a"}):
            with patch.object(main.feed,"_catalog",return_value=({"catalog":"ok"},None,None)) as feed:
                with patch.object(main.current_seasons,"current_season_status",return_value=verified):
                    first=main.virtual_season_status(None)
                    second=main.virtual_season_status(None)
                    self.assertEqual(first,second)
                    self.assertEqual(first["verified_at_utc"],"2026-11-30T09:01:02+00:00")
                    self.assertEqual(feed.call_count,1)
                    main._SEASON_STATUS_CACHE["expiry"]=0
                    main.virtual_season_status(None)
                    self.assertEqual(feed.call_count,2)

    def test_unavailable_feed_never_gets_cached_as_success(self):
        unverified={"status":"unavailable","current_season":None,
                    "active_round":None,"verified_at_utc":None}
        with patch.object(main,"_require_account",return_value={"user_key":"user-a"}):
            with patch.object(main.feed,"_catalog",return_value=([],None,None)) as feed:
                with patch.object(main.current_seasons,"current_season_status",return_value=unverified):
                    self.assertEqual(main.virtual_season_status(None)["status"],"unavailable")
                    self.assertEqual(main.virtual_season_status(None)["status"],"unavailable")
                    self.assertEqual(feed.call_count,2)
                    self.assertIsNone(main._SEASON_STATUS_CACHE["payload"])


if __name__=="__main__":
    unittest.main()
