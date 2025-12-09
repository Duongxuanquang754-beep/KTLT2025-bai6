print("Sinh vien: Duong Xuan Quang")
print("Ma so SV : 245752021610112")
print("###########################")
#################################
class Nguoi(object):
    def getGender(self):
        return "Unknown"

class Nam(Nguoi):
    def getGender(self):
        return "Nam"
class Nu(Nguoi):
    def getGender(self):
        return "Nữ"
# Tạo đối tượng
aNam = Nam()
aNu = Nu()
print(aNam.getGender())
print(aNu.getGender())
