from ultralytics.data.utils import check_det_dataset

if __name__ == '__main__':
    print("[*] Downloading and converting VisDrone-DET2019 to YOLO format...")
    data_dict = check_det_dataset("VisDrone.yaml")
    print(f"[+] Dataset ready at: {data_dict['path']}")