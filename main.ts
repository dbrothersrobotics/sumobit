input.onButtonPressed(Button.A, function () {
    if (Run == false) {
        sumobit.calibrateEdgeThreshold(5)
        sumobit.countdown(SumobitCountdown.Five)
        Run = true
        basic.showLeds(`
            . . # . .
            . # # . .
            . . # . .
            . . # . .
            . # # # .
            `)
    }
})
let Run = false
sumobit.stopMotor(SumobitMotorChannel.Both)
let speed = 255
Run = false
basic.showIcon(IconNames.Heart)
basic.forever(function () {
    if (Run == true) {
        if (sumobit.fetchEdgeValue(SumobitEdgeSelection.Right) <= 70) {
            sumobit.setMotorsSpeed(-100, -100)
            basic.pause(300)
            sumobit.setMotorsSpeed(100, -100)
            basic.pause(150)
        } else if (sumobit.fetchEdgeValue(SumobitEdgeSelection.Left) <= 70) {
            sumobit.setMotorsSpeed(-100, -100)
            basic.pause(300)
            sumobit.setMotorsSpeed(-100, 100)
            basic.pause(150)
        } else if (sumobit.oppSensorDetection(SumobitSensorSelection2.Left)) {
            sumobit.setMotorsSpeed(-120, 120)
        } else if (sumobit.oppSensorDetection(SumobitSensorSelection2.FrontLeft)) {
            sumobit.setMotorsSpeed(0, 120, 9)
        } else if (sumobit.oppSensorDetection(SumobitSensorSelection2.Center)) {
            sumobit.attack(150)
        } else if (sumobit.oppSensorDetection(SumobitSensorSelection2.FrontRight)) {
            sumobit.setMotorsSpeed(120, 0)
        } else if (sumobit.oppSensorDetection(SumobitSensorSelection2.Right)) {
            sumobit.setMotorsSpeed(120, -120)
        } else {
            sumobit.search(SumobitSearch.Defense, 100)
        }
    }
})
