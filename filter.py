import numpy as np

# class Filter:

def threshold(img, t = 128):
    res = np.zeros_like(img)

    res[img > t] = 255
    return res

def threshold_mean(img):
    t = np.floor(np.mean(img))
    return threshold(img, t)

def threshold_median(img):
    t = np.median(img)
    return threshold(img, t)

def histogram(img):
    hist = np.zeros(shape=256, dtype=np.uint8)
    
    for pixel in img:
        hist[pixel] += 1
    
    return hist

def otsu_threshold(img, option="max"):
    hist = histogram(img)
    p = hist / np.sum(hist)     # normalized histogram

    extrema_variance = 0
    target_t = 1

    comparison = lambda a, b : a > b
    
    if option == "min":
        comparison = lambda a, b : a < b

    for t in range(1, 256):
        c1 = p[:t]              # class 1 - would be white
        c2 = p[t:]              # class 2 - would be black

        total1 = np.sum(c1)
        total2 = np.sum(c2)

        if total1 == 0 or total2 == 0:
            continue

        mean1 = np.dot(np.arange(0, t), c1) / total1
        mean2 = np.dot(np.arange(t, 256), c2) / total2

        curr_variance = np.sum(c1) * np.sum(c2) * np.pow(mean1 - mean2, 2)
        # w1(t) * w2(t) * (mu1(t) - mu2(t))^2

        if comparison(curr_variance, extrema_variance):
            target_t = t
            extrema_variance = curr_variance
        

    return threshold(img, target_t)

#
    #     kernel = np.array([
    #     [0, 1, 0],
    #     [1, 0, 1],
    #     [0, 1, 0],
    # ])
    
    # # kernel = np.ones(shape=(5,5))

    # k_h, k_w = kernel.shape
    # pad_h, pad_w = k_h // 2, k_w // 2

    # for i in range(res.shape[0]):
    #     for j in range(res.shape[1]):
    #         region = padded[i:(i+k_h), j:(j+k_w)]

    #         if res[i][j] <= np.floor(np.mean(region)):
    #             res[i][j] = 0
    #         else:
    #             res[i][j] = 255

