
def generate_recommendations(profile, weather):

    recommendations = {
        "skincare": [],
        "haircare": [],
        "weather_tips": [],
    }

    # --------------------------------
    # SKIN TYPE RECOMMENDATIONS
    # --------------------------------

    if profile.skin_type == "oily":
        recommendations["skincare"].append(
            "Consider lightweight, non-comedogenic skincare."
        )

    elif profile.skin_type == "dry":
        recommendations["skincare"].append(
            "Consider a gentle moisturizer to support skin hydration."
        )

    elif profile.skin_type == "sensitive":
        recommendations["skincare"].append(
            "Prefer gentle, fragrance-free products and patch test new products."
        )

    elif profile.skin_type == "combination":
        recommendations["skincare"].append(
            "Consider balancing care for oily and dry areas."
        )

    elif profile.skin_type == "normal":
        recommendations["skincare"].append(
            "Maintain a simple, balanced skincare routine."
        )

    # --------------------------------
    # SKIN CONCERNS
    # --------------------------------

    if profile.skin_concern == "acne":
        recommendations["skincare"].append(
            "Consider acne-friendly, non-comedogenic products."
        )

    elif profile.skin_concern == "dark_spots":
        recommendations["skincare"].append(
            "Daily broad-spectrum sun protection can help prevent dark spots from worsening."
        )

    elif profile.skin_concern == "pigmentation":
        recommendations["skincare"].append(
            "Consistent sun protection is important for pigmentation care."
        )

    # --------------------------------
    # HAIR TYPE
    # --------------------------------

    if profile.hair_type == "curly":
        recommendations["haircare"].append(
            "Consider moisturizing products suitable for curly hair."
        )

    elif profile.hair_type == "coily":
        recommendations["haircare"].append(
            "Consider gentle cleansing and moisture-focused haircare."
        )

    elif profile.hair_type == "wavy":
        recommendations["haircare"].append(
            "Consider lightweight products that support natural waves."
        )

    elif profile.hair_type == "straight":
        recommendations["haircare"].append(
            "Choose haircare according to your scalp condition and hair needs."
        )

    # --------------------------------
    # SCALP TYPE
    # --------------------------------

    if profile.scalp_type == "oily":
        recommendations["haircare"].append(
            "Use a suitable scalp cleanser and avoid excessive product buildup."
        )

    elif profile.scalp_type == "dry":
        recommendations["haircare"].append(
            "Use gentle haircare and avoid excessive harsh cleansing."
        )

    elif profile.scalp_type == "sensitive":
        recommendations["haircare"].append(
            "Prefer gentle, fragrance-free scalp products."
        )

    # --------------------------------
    # WEATHER-BASED RECOMMENDATIONS
    # --------------------------------

    if weather.get("available"):

        temperature = weather.get("temperature")
        humidity = weather.get("humidity")
        uv_index = weather.get("uv_index")

        if temperature is not None:

            if temperature >= 30:
                recommendations["weather_tips"].append(
                    "Hot weather: stay hydrated and consider lightweight skincare."
                )

            elif temperature <= 15:
                recommendations["weather_tips"].append(
                    "Cool weather: consider extra moisturizing care."
                )

        if humidity is not None:

            if humidity >= 70:
                recommendations["weather_tips"].append(
                    "High humidity: lightweight skincare and regular scalp hygiene may be helpful."
                )

            elif humidity <= 35:
                recommendations["weather_tips"].append(
                    "Low humidity: consider adding moisture-supporting skincare and haircare."
                )

        if uv_index is not None:

            if uv_index >= 6:
                recommendations["weather_tips"].append(
                    "High UV: use broad-spectrum SPF 30 or higher and seek shade."
                )

            elif uv_index >= 3:
                recommendations["weather_tips"].append(
                    "Moderate UV: follow sun protection guidance, especially outdoors."
                )

        precipitation = weather.get("precipitation")

        if precipitation is not None and precipitation > 0:
            recommendations["weather_tips"].append(
                "Rain is currently reported. Protect your hair from getting excessively wet."
            )

    return recommendations
