from testcases import *
from PIL import Image, ImageDraw
import xlsxwriter


@用例名称("test_配置验收流程")
@用例描述("""
1. 登录系统
2. 进入工艺管理-流程配置,选择验收配置
3. 选择验收流程
4. 点击提交,流程配置成功
创建人: 刘雪艳
""")
@用例级别(普通)
def test_设置验收流程(new_context):
    with 测试步骤("登录系统"):
        my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    with 测试步骤("进入工艺管理-流程配置,选择验收配置"):
        my_page_中模网.工艺管理_流程设置.navigate()
        my_page_中模网.工艺管理_流程设置.验收配置.click()
    with 测试步骤("选择验收流程"):
        my_page_中模网.工艺管理_流程设置.验收流程.click()
    with 测试步骤("点击提交,流程配置成功"):
        my_page_中模网.工艺管理_流程设置.click_button(my_page_中模网.工艺管理_流程设置.提交)



