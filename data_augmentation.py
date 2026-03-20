import os
import cv2
import numpy as np

# 设置图片所在的文件夹路径
folder_path = 'D://读研相关//projection//yinshuapin//0破洞'  # 替换为你的图片文件夹路径
#folder_path = 'mydata/images/test'  # 替换为你的图片文件夹路径

# 遍历文件夹中的所有图片
for filename in os.listdir(folder_path):
    if filename.endswith(('.png', '.jpg', '.jpeg', '.tiff', '.bmp')):  # 确保是图片文件
        file_path = os.path.join(folder_path, filename)
        image = cv2.imread(file_path)
        # image_copy1 = image.copy()
        image_copy2 = image.copy()
        # image_copy3 = image.copy()
        # image_copy4 = image.copy()



        # # 获取图片的尺寸
        # rows, cols, ch = image.shape
        #
        # # 生成均值为0，标准差为指定值的高斯噪声
        # mean = 0
        # var = 100  # 这里可以调整噪声的强度
        # sigma = var ** 0.5
        # gauss = np.random.normal(mean, sigma, (rows, cols, ch))
        # gauss = gauss.reshape(rows, cols, ch)
        #
        # # 将噪声数据调整到0-255的范围内
        # gauss = np.uint8(gauss)
        #
        # # 将噪声添加到原始图片上
        # noisy = cv2.addWeighted(image, 1, gauss, 0.5, 0)
        #
        # # 保存添加噪声后的图片
        # noise_file_path = os.path.join(folder_path, 'noisy_' + filename)
        # cv2.imwrite(noise_file_path, noisy)
        #
        #
        # #水平反转
        # flipped_image = cv2.flip(image_copy1, 1)
        # # 保存翻转后的图片
        # flip_file_path = os.path.join(folder_path, 'flipped_' + filename)
        # cv2.imwrite(flip_file_path, flipped_image)


        #反转30°
        # 获取图片的尺寸
        (h, w) = image_copy2.shape[:2]

        # 设置旋转中心为图片中心
        center = (w / 2, h / 2)

        # 计算旋转矩阵，旋转30度
        M = cv2.getRotationMatrix2D(center, 30, 1.0)

        # 执行仿射变换（旋转）
        rotated_image = cv2.warpAffine(image_copy2,M, (w, h))

        # 保存旋转后的图片
        rotate_file_path = os.path.join(folder_path, 'rotated_' + filename)
        cv2.imwrite(rotate_file_path, rotated_image)

        #
        # #进行亮度操作
        # brightness_lower = cv2.convertScaleAbs(image_copy3, alpha=1.0, beta=-50)
        # brightness_higher = cv2.convertScaleAbs(image_copy4, alpha=1.0, beta=50)
        #
        # lower_brightness_file_path = os.path.join(folder_path, 'lower_brightness_' + filename)
        # cv2.imwrite(lower_brightness_file_path, brightness_lower)
        #
        # higher_brightness_file_path = os.path.join(folder_path, 'higher_brightness_' + filename)
        # cv2.imwrite(higher_brightness_file_path, brightness_higher)

# print("所有图片的高斯噪声添加完毕并保存。")
# print("所有图片的水平反转完毕并保存。")
print("所有图片的反转30完毕并保存。")
# print("所有图片的亮度操作完毕并保存。")