import datetime


class As_dict:
    def as_dict(self):
        return_dict = self.__dict__
        temp_dict = self.__dict__.copy()
        后缀 = temp_dict.get("后缀", "")
        for key, value in temp_dict.items():
            if value == "" or key == "后缀":
                return_dict.pop(key)
                continue
            if "时间戳" in value:
                value = str(value).replace("时间戳", str(datetime.datetime.now().strftime("%y%m%d%H%M%S")))
                return_dict.update({key: value})
            if 后缀:
                if key == "单位":
                    value = f"{value}"
                    return_dict.update({key: value})
                elif key == "选择供应商":
                    value = f"{value}"
                    return_dict.update({key: value})
                elif key == "材料类别":
                    value = f"{value}"
                    return_dict.update({key: value})
                elif key == "交货日期一键设置":
                    value = f"{value}"
                    return_dict.update({key: value})
                elif key == "交货日期":
                    value = f"{value}"
                    return_dict.update({key: value})
                else:
                    value = f"{value}{后缀}"
                    return_dict.update({key: value})
        return return_dict
