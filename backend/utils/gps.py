def parse_location(lat, lng):
    try:
        lat_val = float(lat) if lat not in [None, "", "null"] else None
        lng_val = float(lng) if lng not in [None, "", "null"] else None
        return lat_val, lng_val
    except Exception:
        return None, None