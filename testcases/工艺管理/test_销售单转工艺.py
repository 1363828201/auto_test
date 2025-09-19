from testcases import *


def test_销售单转工艺(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    销售单号 = my_page_中模网.工艺管理_待转销售单.部分转工艺单()
    工艺流程信息 = dict(设置工艺流程1="3")
    my_page_中模网.工艺管理_发布订单.发布订单(明细数量=1, 工艺流程=工艺流程信息, 内部加工方="技术部")
    my_page_Chloe = PageIns.使用new_context登录并返回实例化的page(new_context, "Chloe")[0]
    for i in range(len(工艺流程信息)):
        my_page_Chloe.工艺管理_新增接收.接收(销售单号)
        my_page_Chloe.工艺管理_新增移交.移交(销售单号)
    my_page_Chloe.page.close()
    my_page_中模网.工艺管理_新增验收.验收(销售单号)
    my_page_中模网.工艺管理_出货列表.出货()

