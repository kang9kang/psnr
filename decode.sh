#!/bin/bash

# 定义输入和输出目录
# input_dirs=("videos/h264_1Mbps" "videos/h264_2Mbps" "videos/h264_4Mbps" "videos/h265_1Mbps" "videos/h265_2Mbps" "videos/h265_4Mbps")
# output_dirs=("frames/h264_1Mbps" "frames/h264_2Mbps" "frames/h264_4Mbps" "frames/h265_1Mbps" "frames/h265_2Mbps" "frames/h265_4Mbps")
input_dirs=("videos/ours_3Mbps" "videos/h264_3Mbps" "videos/h265_3Mbps")
output_dirs=("frames/ours_3Mbps" "frame/h264_3Mbps" "frame/h265_3Mbps")

# 遍历每个输入目录
for i in "${!input_dirs[@]}"; do
  input_dir="${input_dirs[$i]}"
  output_dir="${output_dirs[$i]}"

  # 遍历输入目录中的所有视频文件
  for video_file in "$input_dir"/*; do
    # 提取视频文件名（不带扩展名）
    base_name=$(basename "$video_file" | cut -f 1 -d '.')

    # 创建输出目录到 basename 层级
    mkdir -p "$output_dir/$base_name"

    # 解码视频为帧
    ffmpeg -i "$video_file" -vf fps=25 "$output_dir/$base_name/%04d.png"
  done
done