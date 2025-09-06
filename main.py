def on_button_pressed_a():
    global Run
    if Run == False:
        sumobit.calibrate_edge_threshold(5)
        sumobit.countdown(SumobitCountdown.FIVE)
        Run = True
        basic.show_leds("""
            . . # . .
            . # # . .
            . . # . .
            . . # . .
            . # # # .
            """)
input.on_button_pressed(Button.A, on_button_pressed_a)

Run = False
sumobit.stop_motor(SumobitMotorChannel.BOTH)
speed = 255
Run = False
basic.show_icon(IconNames.HEART)

def on_forever():
    if Run == True:
        if sumobit.fetch_edge_value(SumobitEdgeSelection.RIGHT) <= 70:
            sumobit.set_motors_speed(-100, -100)
            basic.pause(300)
            sumobit.set_motors_speed(100, -100)
            basic.pause(150)
        elif sumobit.fetch_edge_value(SumobitEdgeSelection.LEFT) <= 70:
            sumobit.set_motors_speed(-100, -100)
            basic.pause(300)
            sumobit.set_motors_speed(-100, 100)
            basic.pause(150)
        else:
            if sumobit.opp_sensor_detection(SumobitSensorSelection2.LEFT):
                sumobit.set_motors_speed(-120, 120)
            elif sumobit.opp_sensor_detection(SumobitSensorSelection2.FRONT_LEFT):
                sumobit.set_motors_speed(0, 120, 9)
            elif sumobit.opp_sensor_detection(SumobitSensorSelection2.CENTER):
                sumobit.attack(150)
            elif sumobit.opp_sensor_detection(SumobitSensorSelection2.FRONT_RIGHT):
                sumobit.set_motors_speed(120, 0)
            elif sumobit.opp_sensor_detection(SumobitSensorSelection2.RIGHT):
                sumobit.set_motors_speed(120, -120)
            else:
                sumobit.search(SumobitSearch.DEFENSE, 100)
basic.forever(on_forever)
