def clean_name(name):
    name = " ".join(name.strip().split())
    return name.title()


def clean_phone(phone):
    phone = phone.strip()
    phone = "".join(phone.split())

    if phone.startswith("+20"):
        phone = "0" + phone[3:]

    return phone


def clean_email(email):
    return email.strip().lower()

def validate_phone(phone):
    errors = []

    if not phone.isdigit():
        errors.append("Phone number contains non-digit characters")

    if len(phone) != 11:
        errors.append("Invalid phone number length")

    if not phone.startswith(("010", "011", "012", "015")):
        errors.append("Invalid phone number prefix")

    return errors


def validate_email(email):
    errors = []

    if email.count("@") != 1:
        errors.append("Invalid email address")
    else:
        name, domain = email.split("@")

        if not name or not domain:
            errors.append("Invalid email address")

    if not email.endswith((".com", ".eg")):
        errors.append("Invalid email extension")

    return errors

def main():
    valid_records = []
    rejected_records = []

    with open("contacts_raw.txt", "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue

            name, phone, email = line.strip().split(";")

            name = clean_name(name)
            phone = clean_phone(phone)
            email = clean_email(email)

            errors = []

            errors.extend(validate_phone(phone))
            errors.extend(validate_email(email))

            if len(errors) == 0:
                valid_records.append(f"{name};{phone};{email}")
            else:
                reasons = ", ".join(errors)
                rejected_records.append(
                    f"{name};{phone};{email};{reasons}"
                )

    with open("contacts_clean.txt", "w", encoding="utf-8") as file:
        for record in valid_records:
            file.write(record + "\n")

    with open("rejected.txt", "w", encoding="utf-8") as file:
        for record in rejected_records:
            file.write(record + "\n")

    total = len(valid_records) + len(rejected_records)

    print(f"Total records: {total}")
    print(f"Valid records: {len(valid_records)}")
    print(f"Rejected records: {len(rejected_records)}")

main()