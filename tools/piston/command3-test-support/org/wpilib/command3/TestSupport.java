package org.wpilib.command3;

import org.wpilib.hardware.hal.RobotMode;
import org.wpilib.system.RobotController;

/**
 * Lets exercises run the Commands v3 scheduler without a robot.
 *
 * The scheduler asks the Driver Station which opmode is active and whether the robot is enabled,
 * and reads the robot clock; all of that normally needs a real (or simulated) Driver Station.
 * {@link #init()} swaps in a fixed, enabled teleoperated robot with one opmode, and a clock that only
 * moves when {@link #advance(double)} says so, so runs are deterministic.
 *
 * WPILib 2027 alpha-8 version (alpha-7 used OpModeFetcher; alpha-8 replaced it with
 * RobotStateFetcher, and refuses to run commands on mechanisms while the robot is disabled, so the
 * fake robot reports "enabled").
 *
 * Our own code. It lives in this package only because RobotStateFetcher is package-private.
 */
public final class TestSupport
{
    private static long nanos = 0;

    private TestSupport() {}

    /** Call once, before touching Scheduler. */
    public static void init()
    {
        RobotStateFetcher.setFetcher(new RobotStateFetcher()
        {
            @Override
            long getOpModeId()
            {
                return 0;
            }

            @Override
            String getOpModeName()
            {
                return "test";
            }

            @Override
            RobotMode getRobotMode()
            {
                return RobotMode.TELEOPERATED;
            }

            @Override
            boolean isEnabled()
            {
                return true;
            }
        });
        RobotController.setTimeSource(() -> nanos);
    }

    /** Moves the fake clock forward. */
    public static void advance(double seconds)
    {
        nanos += Math.round(seconds * 1_000_000_000L);
    }
}
