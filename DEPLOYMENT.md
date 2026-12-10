# Deployment attempt

No verified live URL is available. The backend remains runnable locally using the README instructions.

On 10 December 2026, a Render Free Web Service deployment attempt started at 16:18:53 UTC and stopped at 16:20:25 UTC (1 minute 32 seconds, below the agreed 15-minute limit). The application revision available for deployment was `fc8ca2279e1df59212a646dc1c3dcd616eaa3309`; no revision was deployed.

Current official documentation was checked before the attempt: [the first-deploy guide](https://render.com/docs/your-first-deploy) says no payment is required, [Free instance documentation](https://render.com/docs/free) includes Python web services, and [the FAQ](https://render.com/docs/faq) describes suspension or paused builds for accounts without a payment method when included usage is exhausted.

The actual browser attempt opened `https://dashboard.render.com/`, which redirected to `https://dashboard.render.com/login-next` and displayed the Render sign-in form. Clicking its GitHub sign-in button led to GitHub's sign-in form with empty username and password fields. No authenticated Render or GitHub browser session was available in the browser used for this attempt. This does not establish whether the applicant has a Render account elsewhere.

The attempt stopped at that account-access blocker. No service, payment method, paid infrastructure, or deployment configuration was created. No credentials were entered. Because no service was deployed, public `/jobs` and filtered endpoint verification could not be performed; there is no live response or deployed revision to report.

A future attempt requires signing into Render first, then creating a Free Python Web Service from the public source repository. A production WSGI server must be installed and configured before exposing the Flask application; the README's local development command is not a public production start command. Free instances sleep after 15 idle minutes and may need about a minute to wake, according to the Free instance documentation. Deployment and endpoint checks remain unverified.
