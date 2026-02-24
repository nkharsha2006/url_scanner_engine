import tldextract
import whois
import datetime

def analyze_chain(chain):
    score = 0

    for url in chain:
        ext = tldextract.extract(url)
        domain = ext.domain + "." + ext.suffix

        if ext.suffix in ["ru", "tk", "xyz"]:
            score += 10

        if not url.startswith("https"):
            score += 10

        try:
            domain_info = whois.whois(domain)
            creation_date = domain_info.creation_date

            if isinstance(creation_date, list):
                creation_date = creation_date[0]

            if creation_date:
                age = (datetime.datetime.now() - creation_date).days
                if age < 30:
                    score += 20
        except:
            pass

    if len(chain) > 3:
        score += 10

    if score > 40:
        verdict = "MALICIOUS"
    elif score > 20:
        verdict = "SUSPICIOUS"
    else:
        verdict = "SAFE"

    return score, verdict