"""VIP Market Watch direct Combo: exact source, persistence, isolation, pending-only edits."""
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch, MagicMock

from fastapi import HTTPException
from backend import db, main


def current_snapshot():
    return {
        "season":"139585","next_matchday":18,
        "next_round_id":"139585-18",
        "next_round_close_utc":(datetime.now(timezone.utc)+timedelta(minutes=4)).isoformat(),
        "predictions":[
            {"league":"French","target_position":7,"target_home":"AUX",
             "target_away":"LYO","expected":"Under 3.5 FT",
             "research_status":"adaptive-forward","supports":[]},
            {"league":"French","target_position":7,"target_home":"AUX",
             "target_away":"LYO","expected":"BTTS YES",
             "research_status":"adaptive-forward","supports":[]},
        ],
    }


def choice(snapshot,expected="Under 3.5 FT",**changes):
    src=snapshot["predictions"][0]
    values={"season":snapshot["season"],"matchday":snapshot["next_matchday"],
            "round_id":snapshot["next_round_id"],"league":src["league"],
            "target_home":src["target_home"],"target_away":src["target_away"],
            "expected":expected,"selected":True}
    values.update(changes)
    return main.VipComboChoice(**values)


class VipComboTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.dbpatch=patch.object(db,"DB",Path(self.temp.name)/"test.db")
        self.dbpatch.start()
        self.snapshot=current_snapshot()

    def tearDown(self):
        self.dbpatch.stop()
        self.temp.cleanup()

    def _request(self):
        return MagicMock()

    def _route(self,payload,role_vip=True,snapshot=None):
        with patch.object(main,"_require_account",
                          return_value={"user_key":"user-a"}), \
             patch.object(main,"_is_vip",return_value=role_vip), \
             patch.object(main,"_verify_write_origin"):
            with patch.object(main.prepared_markets,"load_snapshot",
                              return_value=self.snapshot if snapshot is None else snapshot):
                return main.vip_combo_select(payload,self._request())

    def test_add_two_markets_same_match_then_remove_one_without_deleting_other(self):
        self._route(choice(self.snapshot))
        self._route(choice(self.snapshot,"BTTS YES"))
        self.assertEqual(len(db.vip_current_combo_keys("user-a","139585",18)),2)
        self.assertEqual(db.vip_current_combo_keys("user-b","139585",18),[])
        self._route(choice(self.snapshot,selected=False))
        self.assertEqual(db.vip_current_combo_keys("user-a","139585",18),
                         [["French","AUX","LYO","BTTS YES"]])
        self._route(choice(self.snapshot,"BTTS YES"))
        self.assertEqual(len(db.vip_current_combo_keys("user-a","139585",18)),1)
        history=db.get_user_history("user-a")
        self.assertTrue(history["last_batch"])
        self.assertEqual(str(history["last_batch"]["matchday"]),"18")

    def test_reject_non_vip_and_expired_and_wrong_round_and_invented_market(self):
        for payload,vip,source in (
            (choice(self.snapshot),False,self.snapshot),
            (choice(self.snapshot,round_id="139585-17"),True,self.snapshot),
            (choice(self.snapshot,expected="Over 9.5 FT"),True,self.snapshot),
            (choice(self.snapshot),True,{
                **self.snapshot,
                "next_round_close_utc":(datetime.now(timezone.utc)-
                                        timedelta(minutes=1)).isoformat()}),
        ):
            with self.subTest(payload=payload,role_vip=vip):
                with self.assertRaises(HTTPException) as caught:
                    self._route(payload,role_vip=vip,snapshot=source)
                self.assertIn(caught.exception.status_code,(403,409))
        self.assertEqual(db.vip_current_combo_keys("user-a","139585",18),[])

    def test_graded_record_remains_immutable(self):
        self._route(choice(self.snapshot))
        con=db.connect()
        try:
            con.execute("UPDATE user_predictions SET outcome='WON' WHERE user_id='user-a'")
            con.commit()
        finally:con.close()
        with self.assertRaises(HTTPException) as caught:
            self._route(choice(self.snapshot,selected=False))
        self.assertEqual(caught.exception.status_code,409)
        con=db.connect()
        try:
            record=con.execute("SELECT selected,outcome FROM user_predictions").fetchone()
            self.assertEqual((record["selected"],record["outcome"]),(1,"WON"))
        finally:con.close()

    def test_origin_verification_is_enforced(self):
        with patch.object(main,"_require_account",return_value={"user_key":"user-a"}):
            with patch.object(main,"_is_vip",return_value=True):
                with patch.object(main,"_verify_write_origin",
                    side_effect=HTTPException(403,"Wrong origin")):
                    with self.assertRaises(HTTPException) as caught:
                        main.vip_combo_select(choice(self.snapshot),self._request())
        self.assertEqual(caught.exception.status_code,403)


if __name__=="__main__":
    unittest.main()
