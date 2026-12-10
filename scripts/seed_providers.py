"""Generate a synthetic provider directory. All names and data are fictional."""
import datetime, json, os, random, sys

random.seed(42)

SPECIALTIES = ["Primary Care", "Orthopedics", "Cardiology", "Dermatology",
               "Endocrinology", "Gastroenterology", "Neurology", "Physical Therapy"]
NETWORKS = ["MERIDIAN_HMO", "ACMECARE_PPO"]
CITIES = [("Albany", "12203"), ("Troy", "12180"), ("Schenectady", "12305"),
          ("Latham", "12110"), ("Saratoga Springs", "12866")]
FIRST = ["Avery", "Jordan", "Priya", "Marcus", "Elena", "Kenji", "Fatima", "Noah",
         "Grace", "Omar", "Lena", "Diego", "Asha", "Victor", "Mei", "Samuel"]
LAST = ["Hartwell", "Okafor", "Lindqvist", "Ramos", "Castellano", "Brennan",
        "Thakkar", "Whitfield", "Ashby", "Moreau", "Delacroix", "Venkat"]


def make_provider(i: int) -> dict:
    specialty = SPECIALTIES[i % len(SPECIALTIES)]
    city, zip_code = random.choice(CITIES)
    days_out = random.randint(1, 45)
    return {
        "provider_id": f"P{i:03d}",
        "name": f"Dr. {random.choice(FIRST)} {random.choice(LAST)}",
        "specialty": specialty,
        "is_pcp": specialty == "Primary Care",
        "networks": random.choice([["MERIDIAN_HMO"], ["ACMECARE_PPO"], NETWORKS]),
        "accepting_new_patients": random.random() < 0.75,
        "onsite_lab": random.random() < 0.4,
        "onsite_imaging": specialty in ("Orthopedics", "Neurology") and random.random() < 0.6,
        "city": city,
        "zip": zip_code,
        "next_available": (datetime.date(2026, 12, 1) + datetime.timedelta(days=days_out)).isoformat(),
    }


providers = [make_provider(i) for i in range(1, 51)]
os.makedirs("data", exist_ok=True)
with open("data/providers.json", "w") as f:
    json.dump(providers, f, indent=2)
print(f"Wrote {len(providers)} providers to data/providers.json")

if "--load" in sys.argv:
    import boto3
    table = boto3.resource("dynamodb", region_name="us-east-2").Table("hna-providers")
    with table.batch_writer() as batch:
        for p in providers:
            batch.put_item(Item=p)
    print("Loaded into DynamoDB table hna-providers")