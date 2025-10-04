from datetime import datetime

combined_content = []
sns_lines = []

for item in items:
    data = item.get("json", {})

    city_name = data.get("name", "Unknown")
    temp = data.get("main", {}).get("temp")
    desc = data.get("weather", [{}])[0].get("description", "")

    timestamp = datetime.utcnow().isoformat()

    combined_content.append({
        "city": city_name,
        "temperature": temp,
        "description": desc,
        "timestamp": timestamp,
        "raw": data
    })

    temp_str = f"{temp}°C" if temp is not None else "N/A"
    sns_lines.append(f"🌍 {city_name}: {temp_str} — {desc}")

# one file + one SNS message only
filename = f"weather-summary-{timestamp}.json"
sns_message = "\n".join(sns_lines)

return [{
    "json": {
        "filename": filename,
        "content": combined_content,
        "sns_subject": "🌤 Weather Summary",
        "sns_message": sns_message
    }
}]
