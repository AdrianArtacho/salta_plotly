# ISSUES

## Issue: `Time axis doesn't match data`

I think the KDE produces some artifact in the way the curves are displayed in the X-axis, which doesn't seem to correspont to the original values. I tried entering values in milliseconds (`multiplication_factor` = 1000) with an additional decimal point (`decimal_point` = 1) and a `min_definition` of 0.1, but the plot looks clunky...

---

## Issue: `layout has changed to tight`

UserWarning: The figure layout has changed to tight

It [seems](https://stackoverflow.com/questions/37309559/using-matplotlib-giving-me-the-following-warning-userwarning-tight-layout) to be a known and [open issue](https://github.com/matplotlib/matplotlib/issues/1852).

---

## Issue: `certificate verify failed`

urllib.error.URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1129)>

[CERTIFICATE_VERIFY_FAILED error](https://stackoverflow.com/questions/50236117/scraping-ssl-certificate-verify-failed-error-for-http-en-wikipedia-org)

If you're using macOS go to Macintosh HD > Applications > Python3.6 folder (or whatever version of python you're using) > double click on "Install Certificates.command".

---
