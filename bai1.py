print("--- EMERGENCY TRIAGE SYSTEM ---")

nhip_tim = int(input("Enter patient's heart rate (bpm): "))

if nhip_tim < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
elif nhip_tim <= 100:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
elif nhip_tim <= 120:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
else:
    print("Priority: RED - Critical condition! Immediate action required.")

print("Triage process completed.")