# trong câu lệnh if else thứ tự sẽ từ if -> elif -> else nên khi để if heart_rate > 100 
# thì chỉ cần lớn hơn 100 nó sẽ chạy câu này trước vào không bào giờ chạy đến 
# elif heart_rate > 120


print("EMERGENCY TRIAGE SYSTEM -")
heart_rate = int(input("Enter patient's heart rate (bpm): "))
# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN Stable. Please wait in the lobby.")
print("Triage process completed.")
