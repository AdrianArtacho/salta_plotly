# Notation: PLOTLY

Following instructions from:

<https://towardsdatascience.com/8-visualizations-with-python-to-handle-multiple-time-series-data-19b5b2e66dd0>

---

## USAGE

Just run some of the scripts on the root folder.

---

## ISSUES

### #1 | False

Remebter

---

### #2 | UserWarning: The figure layout has changed to tight

It [seems](https://stackoverflow.com/questions/37309559/using-matplotlib-giving-me-the-following-warning-userwarning-tight-layout) to be a known and [open issue](https://github.com/matplotlib/matplotlib/issues/1852).

### #3 | urllib.error.URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1129)>

<https://stackoverflow.com/questions/50236117/scraping-ssl-certificate-verify-failed-error-for-http-en-wikipedia-org>

If you're using macOS go to Macintosh HD > Applications > Python3.6 folder (or whatever version of python you're using) > double click on "Install Certificates.command".
