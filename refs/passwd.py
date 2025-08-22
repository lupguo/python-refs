import random
import string


def generate_password(length=16):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password


# 生成一个16个字符的随机密码
for i in range(10):
    print(i, "=>", generate_password(16))

# 示例输出: 'p@L9#x$Q!2&zW7^'
