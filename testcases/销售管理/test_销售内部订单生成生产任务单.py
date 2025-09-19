from testcases import *


def test_销售内部订单生成生产任务单(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.销售管理_内部订单列表.生成生产任务单()

