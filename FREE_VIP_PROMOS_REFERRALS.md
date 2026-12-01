# Free and VIP memberships, promotions, and referrals

This document records an earlier membership configuration. Verify live pricing and availability in BPV before quoting plans.

- **Public signup**: /signup; each adult 25+ selects a permanent password and receives a Free membership. Set PREDICTOR_SIGNUP_ENABLED=false to suspend new registrations.
- **Free access**: administrators choose each one-time release from Admin > Free Access, using **Open now** or scheduling any chosen future start (no daily recurring time). Each release is limited server-side to five consecutive estimated five-minute matchdays from EPL/English and Dutch virtual leagues, using the same engine as VIP. Free members cannot fetch VIP history or save My Combo picks. No releases are configured by default, so free access starts closed.
- **VIP access**: existing 15 matchdays/day and original prices (daily 5,000; weekly 20,000; monthly 60,000; annual 500,000; lifetime 1,000,000 UGX).
- **Upgrade/renewal**: signed-in members use /purchase, enter payment details and proof. An administrator independently verifies receipt and approves the request; the **existing account** gains VIP, without creating duplicate credentials. Rejected requests leave Free intact.
- **Admin promotions**: Admin > Promotions; create a plan-specific discounted UGX price such as 5,000 for Weekly. Optional code (otherwise automatic), optional start/end dates, enabled/disabled toggle. Standard price is never overwritten. Checkout stores the quoted UGX at submission.
- **Referrals**: member dashboard > Invite friends. /r/BP... link records visits, signup attribution and first manually approved VIP conversion. No rewards or automatic payouts.
- **Live payments**: PREDICTOR_PURCHASE_ENABLED defaults false; enable only when ready to receive and independently verify actual transfers. Screenshots do not establish payment settlement.
- **Public URL**: Set PREDICTOR_PUBLIC_BASE_URL to a stable HTTPS origin so referral and activation links don't point to localhost.
- **Important limitations**: Free-release windows use existing *estimated* virtual-football five-minute timing; monitor actual alignment and live feed availability. Admin releases can be stopped or removed. SQLite is not cloud-persistent by default. Public signup still needs email verification, anti-spam/rate limiting, CSRF review, and browser compatibility testing before a large public launch. This release is not a fully hardened production deployment.
