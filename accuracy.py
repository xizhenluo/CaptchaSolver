accuracy.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
to calculate the accuracy of the model

usage:
    python eval_captcha.py stuff.txt label.csv

where:
    - stuff.txt: prediction output file: with format "filename.png, PREDICTED_TEXT" each line
    - label.csv: standard labels file, with format "filename, TRUE_TEXT" each line

output:
    - total captcha
    - captcha accuracy
    - character accuracy
"""

import csv
import argparse

def compute_accuracy(stuff_path, label_path):
    # read label.csv and store as {id: label}
    label_dict = {}
    with open(label_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 2:
                continue
            key = row[0].strip()
            value = row[1].strip("?")
            label_dict[key] = value

    total_captchas = 0
    correct_captchas = 0
    total_chars = 0
    correct_chars = 0

    # read predictions output stuff.txt
    with open(stuff_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            try:
                file_name, pred = [x.strip() for x in line.split(',', 1)]
            except ValueError:
                print(f"skip lines with format errors: {line}")
                continue

            # remove suffix
            key = file_name.replace('.png', '').strip()
            key = key.split("_")[0]

            # search standard label
            if key not in label_dict:
                print(f"not found: {key}")
                continue

            true_label = label_dict[key]

            # correct entirely
            total_captchas += 1
            if pred == true_label:
                correct_captchas += 1

            # correct character by character
            min_len = min(len(pred), len(true_label))
            for i in range(min_len):
                if pred[i] == true_label[i]:
                    correct_chars += 1
            total_chars += len(true_label)

    # calculate
    captcha_acc = correct_captchas / total_captchas if total_captchas > 0 else 0
    char_acc = correct_chars / total_chars if total_chars > 0 else 0

    print(f"total captcha: {total_captchas}")
    print(f"captcha accuracy: {captcha_acc:.4f}")
    print(f"character accuracy:   {char_acc:.4f}")

    return captcha_acc, char_acc


def main():
    parser = argparse.ArgumentParser(description="calculate accuracy of the model")
    parser.add_argument("stuff", help="output prediction file of model: stuff.txt")
    parser.add_argument("label", help="standard label file: label.csv")
    args = parser.parse_args()

    compute_accuracy(args.stuff, args.label)


if __name__ == "__main__":
    main()