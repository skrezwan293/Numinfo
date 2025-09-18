from termcolor import colored
import phonenumbers
import pyfiglet
from phonenumbers import geocoder, carrier, timezone, number_type, PhoneNumberType, PhoneNumberFormat

banner = pyfiglet.figlet_format("NumInfo")
# 🔒 Custom blacklist for spam/abuse detection
blacklist = ["+911234567890", "+919876543210"]

def phone_info(number):
    try:
        parsed = phonenumbers.parse(number, None)

        if not phonenumbers.is_valid_number(parsed):
            return colored("❌ Invalid phone number.", "red")

        # 📍 Basic Info
        country = geocoder.description_for_number(parsed, "en")
        operator = carrier.name_for_number(parsed, "en")
        timezones = timezone.time_zones_for_number(parsed)

        # 📞 Number Type
        type_map = {
            PhoneNumberType.MOBILE: "Mobile",
            PhoneNumberType.FIXED_LINE: "Landline",
            PhoneNumberType.TOLL_FREE: "Toll-Free",
            PhoneNumberType.VOIP: "VoIP",
        }
        num_type = type_map.get(number_type(parsed), "Unknown")

        # ✅ Format Checks
        is_possible = phonenumbers.is_possible_number(parsed)
        is_valid = phonenumbers.is_valid_number(parsed)
        formatted = phonenumbers.format_number(parsed, PhoneNumberFormat.E164)

        # ⚠️ Blacklist Check
        if formatted in blacklist:
            spam_status = colored("⚠️ Blacklisted number — possible spam", "red")
        else:
            spam_status = colored("🟢 Number not in blacklist", "green")

        

        return f"""
📱 Number: {formatted}
🌍 Country/Region: {country}
🏢 Carrier: {operator}
⏰ Timezone(s): {', '.join(timezones)}
📞 Type: {num_type}
✅ Valid Format: {is_valid}
📏 Possible Length: {is_possible}
{spam_status}
"""
    except Exception as e:
        return colored(f"Error: {str(e)}", "red")

# -------- Main Loop --------
while True:
    print(colored(banner, "green"))
    user_number = input(colored("Enter Phone Number with + and country code: ", "magenta"))
    print(phone_info(user_number))

    choice = input(colored("\nDo you want to try again? (y/n): ", "yellow")).strip().lower()
    if choice != "y":
        print(colored("Goodbye 👋", "cyan"))
        break
