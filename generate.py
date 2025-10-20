generate.py
#!/usr/bin/env python3

import os
import numpy
import random
import string
import cv2
import argparse
import captcha.image

import hashlib
import csv

def safe_filename(text: str, ext=".png"):
    encoded = text.encode('utf-8')
    hash_str = hashlib.md5(encoded).hexdigest()
    return hash_str + ext

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--width', help='Width of captcha image', type=int)
    parser.add_argument('--height', help='Height of captcha image', type=int)
    parser.add_argument('--length', help='Length of captchas in characters', type=int)
    parser.add_argument('--count', help='How many captchas to generate', type=int)
    parser.add_argument('--output-dir', help='Where to store the generated captchas', type=str)
    parser.add_argument('--symbols', help='File with the symbols to use in captchas', type=str)
    args = parser.parse_args()

    if args.width is None:
        print("Please specify the captcha image width")
        exit(1)

    if args.height is None:
        print("Please specify the captcha image height")
        exit(1)

    if args.length is None:
        print("Please specify the captcha length")
        exit(1)

    if args.count is None:
        print("Please specify the captcha count to generate")
        exit(1)

    if args.output_dir is None:
        print("Please specify the captcha output directory")
        exit(1)

    if args.symbols is None:
        print("Please specify the captcha symbols file")
        exit(1)

    # font configuration
    font_paths = ["Ring of Kerry.otf", "The Jjester.otf"]

    captcha_generator = captcha.image.ImageCaptcha(width=args.width, height=args.height, fonts=font_paths)
    # captcha_generator = captcha.image.ImageCaptcha(width=args.width, height=args.height)
    symbols_file = open(args.symbols, 'r', encoding='utf-8')
    captcha_symbols = symbols_file.readline().strip()
    valid_symbols = captcha_symbols.replace('?', '')
    symbols_file.close()

    print("Generating captchas with symbol set {" + captcha_symbols + "}")

    if not os.path.exists(args.output_dir):
        print("Creating output directory " + args.output_dir)
        os.makedirs(args.output_dir)

    mapping_path = "labels.csv"
    file_exists = os.path.exists(mapping_path)
    with open(mapping_path, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["filename", "label"])

        for i in range(args.count):
            # generate a random str with length between 1 and max_length, then padding with placeholder symbol
            valid_length = random.randint(1, args.length)
            random_str = ''.join([random.choice(valid_symbols) for j in range(valid_length)])
            filename_str = random_str + '?' * (args.length - valid_length)
            hash_name = hashlib.md5(random_str.encode('utf-8')).hexdigest()

            # print(f"i = {i}, valid_length = {valid_length}, random_str = {random_str}")
            print(f"current {i}/{args.count}, progress %f", i/args.count)

            # image_path = os.path.join(args.output_dir, filename_str + '.png')
            image_path = os.path.join(args.output_dir, hash_name + '.png')
            if os.path.exists(image_path):
                version = 1
                while os.path.exists(os.path.join(args.output_dir, hash_name + '_' + str(version) + '.png')):
                    version += 1
                image_path = os.path.join(args.output_dir, hash_name + '_' + str(version) + '.png')

            image = numpy.array(captcha_generator.generate_image(random_str))
            cv2.imwrite(image_path, image)
            writer.writerow([hash_name, filename_str])

if __name__ == '__main__':
    main()