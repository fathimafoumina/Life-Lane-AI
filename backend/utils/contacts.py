def get_municipal_contact(lat=None, lng=None):
    if lat is not None:
        lat = float(lat)

        if 12.8 <= lat <= 13.3:
            return {
                "municipality": "Chennai Corporation",
                "municipal_number": "044-25384520"
            }

    return {
        "municipality": "Default Municipal Office",
        "municipal_number": "1800123456"
    }


def get_ambulance_contact():
    return {
        "ambulance_number": "108"
    }