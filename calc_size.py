"""计算输入文件所有文件的总大小，分别统计出视频与非视频的总大小"""
import sys
import os
import json
from pathlib import Path


# 常见的视频文件扩展名
VIDEO_EXTENSIONS = {
    'mp4', 'avi', 'mkv', 'mov', 'wmv', 'flv', 'webm', 'm4v', '3gp',
    'rm', 'rmvb', 'vob', 'ts', 'mpg', 'mpeg', 'f4v', 'asf', 'divx',
    'ogv', 'm2v', 'mts', 'm2ts', 'qt', 'yuv', 'dat', 'swf'
}


def format_size(size_bytes):
    """格式化文件大小，转换为合适的单位"""
    if size_bytes == 0:
        return "0 B"
    
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    unit_index = 0
    size = float(size_bytes)
    
    while size >= 1024 and unit_index < len(units) - 1:
        size /= 1024
        unit_index += 1
    
    return f"{size:.2f} {units[unit_index]}"


def is_video_file(file_path):
    """判断文件是否为视频文件"""
    ext = Path(file_path).suffix.lower().lstrip('.')
    return ext in VIDEO_EXTENSIONS


def parse_file(input_file):
    """解析输入文件，统计文件大小"""
    total_size = 0
    video_size = 0
    non_video_size = 0
    video_count = 0
    non_video_count = 0
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                
                # 解析 JSON Lines 格式
                try:
                    item = json.loads(line)
                except json.JSONDecodeError as e:
                    print(f"警告: 第 {line_num} 行 JSON 格式不正确，跳过: {line[:50]}...", file=sys.stderr)
                    continue
                
                # 从 JSON 对象中提取字段
                file_path = item.get('full_path', '')
                try:
                    file_size = int(item.get('file_size', 0))
                except (ValueError, TypeError):
                    print(f"警告: 第 {line_num} 行文件大小格式不正确，跳过: {line[:50]}...", file=sys.stderr)
                    continue
                
                total_size += file_size
                
                if is_video_file(file_path):
                    video_size += file_size
                    video_count += 1
                else:
                    non_video_size += file_size
                    non_video_count += 1
    
    except FileNotFoundError:
        print(f"错误: 文件 '{input_file}' 不存在", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"错误: 读取文件时发生异常: {e}", file=sys.stderr)
        sys.exit(1)
    
    return {
        'total_size': total_size,
        'video_size': video_size,
        'non_video_size': non_video_size,
        'video_count': video_count,
        'non_video_count': non_video_count
    }


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法: python calc_size.py <输入文件>")
        print("示例: python calc_size.py output/dir_03运动养生_20251124-2137.txt")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    if not os.path.exists(input_file):
        print(f"错误: 文件 '{input_file}' 不存在", file=sys.stderr)
        sys.exit(1)
    
    print(f"正在分析文件: {input_file}")
    print("-" * 60)
    
    stats = parse_file(input_file)
    
    # 输出统计结果
    print(f"\n统计结果:")
    print(f"  总文件数: {stats['video_count'] + stats['non_video_count']}")
    print(f"  视频文件数: {stats['video_count']}")
    print(f"  非视频文件数: {stats['non_video_count']}")
    print(f"\n文件大小统计:")
    print(f"  总大小: {format_size(stats['total_size'])} ({stats['total_size']:,} 字节)")
    print(f"  视频文件总大小: {format_size(stats['video_size'])} ({stats['video_size']:,} 字节)")
    print(f"  非视频文件总大小: {format_size(stats['non_video_size'])} ({stats['non_video_size']:,} 字节)")
    
    if stats['total_size'] > 0:
        video_percentage = (stats['video_size'] / stats['total_size']) * 100
        non_video_percentage = (stats['non_video_size'] / stats['total_size']) * 100
        print(f"\n占比:")
        print(f"  视频文件占比: {video_percentage:.2f}%")
        print(f"  非视频文件占比: {non_video_percentage:.2f}%")


if __name__ == '__main__':
    main()
