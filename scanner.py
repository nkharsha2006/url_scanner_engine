import sys
from redirect_analyzer import get_redirect_chain
from risk_engine import analyze_chain

if len(sys.argv) != 2:
    print("Usage: python scanner.py <url>")
    sys.exit()

url = sys.argv[1]

print("\nScanning:", url)

chain = get_redirect_chain(url)

print("\nRedirect Chain:")
for i, link in enumerate(chain):
    print(f"{i+1}. {link}")

score, verdict = analyze_chain(chain)

print("\nFinal Score:", score)
print("Verdict:", verdict)