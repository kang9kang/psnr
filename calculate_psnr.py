import os
import cv2
import numpy as np
from tqdm import tqdm  # 导入 tqdm

def calculate_psnr(img1, img2):
    """计算两张图片的 PSNR 值"""
    mse = np.mean((img1 - img2) ** 2)
    if mse == 0:
        return float('inf')  # 如果 MSE 为 0，PSNR 为无穷大
    PIXEL_MAX = 255.0
    return 20 * np.log10(PIXEL_MAX / np.sqrt(mse))

def process_frames(base_dir, classb_dir):
    """遍历 base_dir 中的所有视频目录，与 classb_dir 中的对应视频帧计算 PSNR"""
    for video_dir in tqdm(os.listdir(base_dir), desc="处理视频目录"):
        video_path = os.path.join(base_dir, video_dir)
        classb_video_path = os.path.join(classb_dir)

        if not os.path.isdir(video_path):
            print(f"跳过 {video_dir}，因为它不是目录")
            continue

        print(f"处理视频目录: {video_dir}")

        # 遍历视频目录中的所有子目录（如 video1, video2）
        for sub_video_dir in tqdm(os.listdir(video_path), desc=f"处理 {video_dir} 的子目录", leave=False):
            sub_video_path = os.path.join(video_path, sub_video_dir)
            classb_sub_video_path = os.path.join(classb_video_path, sub_video_dir)

            if not os.path.isdir(sub_video_path) or not os.path.isdir(classb_sub_video_path):
                print(f"跳过 {sub_video_dir}，因为对应目录不存在")
                continue

            print(f"  处理子目录: {sub_video_dir}")
            psnr_values = []

            # 遍历子目录中的所有帧
            for frame_name in tqdm(sorted(os.listdir(sub_video_path)), desc=f"处理 {sub_video_dir} 的帧", leave=False):
                frame_path = os.path.join(sub_video_path, frame_name)
                classb_frame_path = os.path.join(classb_sub_video_path, frame_name)

                if not os.path.exists(classb_frame_path):
                    print(f"    跳过帧 {frame_name}，因为在 ClassB 中不存在对应帧")
                    continue

                # 读取帧
                frame = cv2.imread(frame_path)
                classb_frame = cv2.imread(classb_frame_path)

                if frame is None or classb_frame is None:
                    print(f"    跳过帧 {frame_name}，因为无法读取")
                    continue

                # 计算 PSNR
                psnr = calculate_psnr(frame, classb_frame)
                psnr_values.append(psnr)

            # 输出子目录的 PSNR 结果
            if psnr_values:
                avg_psnr = sum(psnr_values) / len(psnr_values)
                print(f"  子目录 {sub_video_dir} 的平均 PSNR: {avg_psnr:.2f}")
            else:
                print(f"  子目录 {sub_video_dir} 没有有效的 PSNR 计算结果")

if __name__ == "__main__":
    # 定义帧目录
    frames_dir = "frame"
    classb_dir = os.path.join(frames_dir, "ClassB")

    # 遍历 frames 目录下的所有视频目录
    process_frames(frames_dir, classb_dir)