from testcases import *
from PIL import Image, ImageDraw
import xlsxwriter


@用例名称("test_综合检为合格")
@用例描述("""
1. 登录系统
2.综合检为合格
创建人: 刘雪艳
""")
@用例级别(普通)
def test_综合检为合格(new_context):
    with 测试步骤("登录系统"):
        my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    with 测试步骤("综合检为合格"):
        my_page_中模网.工艺管理_工艺品质检验.综合检_合格()

