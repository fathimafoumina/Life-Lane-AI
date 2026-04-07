import os
import json
import shutil
import h5py


def clean_config(obj):
    if isinstance(obj, dict):
        # Remove unsupported keys
        obj.pop("quantization_config", None)
        obj.pop("optional", None)

        # Fix InputLayer config
        if obj.get("class_name") == "InputLayer" and "config" in obj:
            cfg = obj["config"]

            if "batch_shape" in cfg:
                cfg["batch_input_shape"] = cfg.pop("batch_shape")

            cfg.pop("optional", None)

        for key, value in list(obj.items()):
            obj[key] = clean_config(value)

    elif isinstance(obj, list):
        obj = [clean_config(x) for x in obj]

    return obj


def fix_h5_model(src_path, dst_path):
    if not os.path.exists(src_path):
        print(f"Source file not found: {src_path}")
        return

    shutil.copyfile(src_path, dst_path)

    with h5py.File(dst_path, "r+") as f:
        model_config = f.attrs.get("model_config")

        if model_config is None:
            print(f"No model_config found in: {src_path}")
            return

        if isinstance(model_config, bytes):
            model_config = model_config.decode("utf-8")

        config_json = json.loads(model_config)
        cleaned_config = clean_config(config_json)

        f.attrs.modify("model_config", json.dumps(cleaned_config))
        print(f"Fixed model saved: {dst_path}")


if __name__ == "__main__":
    base_dir = os.path.join(os.getcwd(), "models")

    drowsy_src = os.path.join(base_dir, "drowsiness_model.h5")
    drowsy_dst = os.path.join(base_dir, "drowsiness_model_fixed.h5")

    pothole_src = os.path.join(base_dir, "pothole_model.h5")
    pothole_dst = os.path.join(base_dir, "pothole_model_fixed.h5")

    fix_h5_model(drowsy_src, drowsy_dst)
    fix_h5_model(pothole_src, pothole_dst)

    print("Done.")