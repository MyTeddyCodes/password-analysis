import pandas as pd
import matplotlib.pyplot as plt
import requests
import hashlib

# --- SECTION 1: THE RESEARCHER (API) ---
# This function talks to the internet to find out if a password is "leaked."
def check_leaks(password):
    # We turn the password into a 'hash' (a fingerprint) so the internet 
    # never sees your actual password. Security first!
    sha1 = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    
    # We send the 'prefix' to the Pwned Passwords API
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)
    
    # We look through the results for a match
    for line in response.text.splitlines():
        found_hash, count = line.split(':')
        if found_hash == suffix:
            return int(count)
    return 0

# --- SECTION 2: THE ORGANIZER (PANDAS) ---
# We create a list of passwords to test. 
# "123456" is famous for being hacked. "Root_Ubuntu_2026" should be safe.
test_list = ["123456", "password", "qwerty", "Root_Ubuntu_2026!"]
data_results = []

print("Searching global breach databases...")

for p in test_list:
    leak_count = check_leaks(p)
    data_results.append({"Password": p, "Breaches": leak_count})

# We put this into a Pandas DataFrame (A digital table)
df = pd.DataFrame(data_results)
print("\n--- RESULTS TABLE ---")
print(df)

# --- SECTION 3: THE ARTIST (MATPLOTLIB) ---
# We turn the table into a visual Bar Chart.
plt.figure(figsize=(10, 6))
plt.bar(df['Password'], df['Breaches'], color='red')
plt.title('How Many Times Have These Passwords Been Leaked?')
plt.ylabel('Number of Leaks (In Millions)')

# Since we are on a tablet, we save the graph as a picture file.
plt.savefig('my_security_report.png')
print("\nSuccess! Chart saved as 'my_security_report.png'")

