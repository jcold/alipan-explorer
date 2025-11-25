"""导出阿里云盘目录结构"""
from aligo import Aligo, BaseFile
from datetime import datetime
import os
import time
import json

if __name__ == '__main__':
    # 记录开始时间
    start_time = time.time()
    
    # 指定多个开始路径
    start_paths = [
        '03运动养生',
        '07饮食',
    ]
    
    # 创建 output 目录
    output_dir = 'output'
    os.makedirs(output_dir, exist_ok=True)
    
    # 生成日期时间字符串
    date_str = datetime.now().strftime('%Y%m%d-%H%M')
    
    ali = Aligo()
    
    # 遍历每个开始路径
    for start_path in start_paths:
        # 获取文件夹对象
        folder = ali.get_folder_by_path(start_path)
        if folder is None:
            print(f"警告: 路径 {start_path} 不存在，跳过")
            continue
        
        # 路径化处理：将 / 替换为 --
        path_safe = start_path.strip('/').replace('/', '--')
        if not path_safe:
            path_safe = 'root'
        
        # 生成文件名
        filename = os.path.join(output_dir, f'dir_{path_safe}_{date_str}.txt.tmp')
        
        # 自增 ID 计数器（使用列表以便在嵌套函数中修改）
        item_id = [0]
        
        def handle(path: str, f: BaseFile):
            # 只保存文件，不保存文件夹
            if f.type == 'file':
                item_id[0] += 1
                if path:
                    full_path = os.path.join(start_path, path, f.name)
                else:
                    full_path = os.path.join(start_path, f.name)
                file_size = f.size if f.size is not None else 0
                file_id = f.file_id if f.file_id is not None else ''
                content_hash_name = f.content_hash_name if f.content_hash_name is not None else ''
                content_hash = f.content_hash if f.content_hash is not None else ''
                with open(filename, 'a', encoding='utf-8') as file:
                    item = {
                        'id': item_id[0],
                        'full_path': full_path,
                        'file_id': file_id,
                        'file_size': file_size,
                        'content_hash_name': content_hash_name,
                        'content_hash': content_hash,
                    }
                    file.write(json.dumps(item, ensure_ascii=False) + '\n')
        
        # 遍历该路径下的所有文件
        ali.walk_files(handle, parent_file_id=folder.file_id)
        
        # 程序运行完成后，去掉 .tmp 后缀
        final_filename = filename.replace('.tmp', '')
        os.rename(filename, final_filename)
        print(f"完成: {start_path} -> {final_filename}")
    
    # 计算并输出总耗时
    end_time = time.time()
    elapsed_time = end_time - start_time
    if elapsed_time >= 60:
        elapsed_minutes = elapsed_time / 60
        print(f"总耗时: {elapsed_minutes:.2f} 分钟")
    else:
        print(f"总耗时: {elapsed_time:.2f} 秒")

