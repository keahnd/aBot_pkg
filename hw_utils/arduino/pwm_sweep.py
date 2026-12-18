import serial, time

COUNTS_PER_REV = 1973
PWMS = list(range(20, 256, 10)) + [255]
CPL = [15, 25, 50, 97]

ser = serial.Serial('/dev/ttyACM0', 57600, timeout=1)
time.sleep(2)  # the Uno resets every time the port is opened
ser.reset_input_buffer()

def cmd(s):
    ser.write((s + '\r').encode())
    return ser.readline().decode().strip()

def read_enc():
    left, right = cmd('e').split()
    return int(left), int(right), time.monotonic()

def sweep(sign):
    print(f"\n{'PWM':>5} {'Left RPM':>9} {'Right RPM':>10}")
	current_l_cpl, curr_r_cpl = 0, 0
	for cpl in CPL:
		p = sign * cpl
		start_time = time.monotonic()
		while abs(current_l_cpl - cpl) > 2 and abs(curr_r_cpl - cpl) > 2:
			cmd(f'm {p} {p}')
			time.sleep(1.0)            # let it reach steady speed
			cmd(f'm {p} {p}')          # resend so the 2 s auto stop doesn't fire
			l0, r0, t0 = read_enc()
			time.sleep(1.0)
			l1, r1, t1 = read_enc()
			dt = t1 - t0
			l_rpm = (l1 - l0) / COUNTS_PER_REV / dt * 60
			r_rpm = (r1 - r0) / COUNTS_PER_REV / dt * 60
			print(f"{p:>5} {l_rpm:>9.1f} {r_rpm:>10.1f}")
		

try:
    sweep(+1)
    cmd('o 0 0')
    time.sleep(1)
    sweep(-1)
finally:
    cmd('o 0 0')
    ser.close()