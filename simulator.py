import math
import random
import signal
import sys
import time
from threading import Thread

from pynput import keyboard, mouse

# --- Configuration ---
# Hotkey to STOP the simulator
STOP_KEY = keyboard.Key.f7

# Mouse Click Configuration (1-10 seconds as requested)
MIN_CLICK_INTERVAL = 1.0  # Minimum time (seconds) between clicks
MAX_CLICK_INTERVAL = 10.0  # Maximum time (seconds) between clicks

# Key Press Configuration
KEY_PRESS_RATE_MINUTES = 1.5  # Average keypress frequency (1 keypress per 1.5 minutes)

# Mouse Movement Configuration
MIN_MOVE_DISTANCE = 5  # Minimum pixels to move
MAX_MOVE_DISTANCE = 80  # Maximum pixels to move the mouse randomly

# Human-like behavior settings
MOVEMENT_SMOOTHNESS = 8  # Number of steps for smooth mouse movement (higher = smoother)
PAUSE_BEFORE_CLICK = True  # Add a small pause before clicking (more human-like)
DOUBLE_CLICK_CHANCE = 0.15  # 15% chance of double-clicking
MOVEMENT_CURVE = True  # Use curved movement instead of straight lines

# --- Global State ---
running = True
keyboard_controller = keyboard.Controller()
mouse_controller = mouse.Controller()


def ease_in_out_quad(t):
    """Easing function for smoother movement (quadratic)."""
    if t < 0.5:
        return 2 * t * t
    return -1 + (4 - 2 * t) * t


def smooth_mouse_move(start_x, start_y, end_x, end_y, duration=0.3):
    """
    Move mouse smoothly from start to end position with human-like curve.

    Args:
        start_x, start_y: Starting coordinates
        end_x, end_y: Ending coordinates
        duration: Time to complete the movement in seconds
    """
    steps = MOVEMENT_SMOOTHNESS

    for i in range(steps + 1):
        t = i / steps

        # Apply easing for more natural acceleration/deceleration
        eased_t = ease_in_out_quad(t)

        if MOVEMENT_CURVE:
            # Add a slight curve to the movement (more human-like)
            # Create a control point for a quadratic bezier curve
            mid_x = (start_x + end_x) / 2 + random.randint(-20, 20)
            mid_y = (start_y + end_y) / 2 + random.randint(-20, 20)

            # Quadratic Bezier curve formula
            term1 = (1 - eased_t) ** 2 * start_x
            term2 = 2 * (1 - eased_t) * eased_t * mid_x
            term3 = eased_t ** 2 * end_x
            x = term1 + term2 + term3
            yterm1 = (1 - eased_t) ** 2 * start_y
            yterm2 = 2 * (1 - eased_t) * eased_t * mid_y
            yterm3 = eased_t ** 2 * end_y
            y = yterm1 + yterm2 + yterm3
        else:
            # Linear interpolation with easing
            x = start_x + (end_x - start_x) * eased_t
            y = start_y + (end_y - start_y) * eased_t

        try:
            mouse_controller.position = (int(x), int(y))
            # Variable delay between movement steps (more human-like)
            time.sleep(duration / steps + random.uniform(-0.01, 0.01))
        except Exception as e:
            print(f"Mouse movement error: {e}")
            break


def simulate_mouse_action():
    """Performs a human-like mouse click and movement."""

    # 1. Get current position
    try:
        current_x, current_y = mouse_controller.position

        # 2. Calculate random movement distance (variable - more human-like)
        # Sometimes small movements, sometimes larger ones
        movement_type = random.random()

        if movement_type < 0.6:  # 60% - small movements
            distance = random.randint(MIN_MOVE_DISTANCE, MAX_MOVE_DISTANCE // 2)
        elif movement_type < 0.9:  # 30% - medium movements
            distance = random.randint(MAX_MOVE_DISTANCE // 2, MAX_MOVE_DISTANCE)
        else:  # 10% - larger movements
            distance = random.randint(MAX_MOVE_DISTANCE, MAX_MOVE_DISTANCE * 2)

        # Random angle for movement direction
        angle = random.uniform(0, 2 * math.pi)
        delta_x = int(distance * math.cos(angle))
        delta_y = int(distance * math.sin(angle))

        new_x = current_x + delta_x
        new_y = current_y + delta_y

        # 3. Smooth movement to new position
        movement_duration = random.uniform(0.2, 0.5)
        smooth_mouse_move(current_x, current_y, new_x, new_y, movement_duration)

        # 4. Human-like pause before clicking (sometimes)
        if PAUSE_BEFORE_CLICK and random.random() < 0.7:  # 70% of the time
            time.sleep(random.uniform(0.05, 0.2))

    except Exception as e:
        print(f"Mouse movement error: {e}")

    # 5. Decide click type with weighted randomness (left clicks are more common)
    click_choice = random.random()

    if click_choice < 0.85:  # 85% left click
        click_type = mouse.Button.left

        # Check for double-click
        if random.random() < DOUBLE_CLICK_CHANCE:
            mouse_controller.click(click_type, 2)  # Double click
            print(
                f"Mouse Double-Clicked: {click_type.name} at {mouse_controller.position}"
            )
        else:
            mouse_controller.click(click_type)
            print(f"Mouse Clicked: {click_type.name} at {mouse_controller.position}")
    else:  # 15% right click
        click_type = mouse.Button.right
        mouse_controller.click(click_type)
        print(f"Mouse Clicked: {click_type.name} at {mouse_controller.position}")

    # 6. Tiny delay after click (human reaction time)
    time.sleep(random.uniform(0.05, 0.15))


def simulate_keypress():
    """Performs a random key press from a safe list with human-like timing."""

    # Expanded set of safe keys for more variety
    safe_keys = [
        keyboard.Key.shift,
        keyboard.Key.ctrl,
        keyboard.Key.alt,
        "a",
        "s",
        "d",
        "f",
        "g",
        "h",
        "j",
        "k",
        "l",
        "z",
        "x",
        "c",
        "v",
        "b",
        "n",
        "m",
        keyboard.Key.space,
        keyboard.Key.tab,
    ]

    key_to_press = random.choice(safe_keys)

    # Human-like key press duration (varies)
    press_duration = random.uniform(0.05, 0.15)

    try:
        if isinstance(key_to_press, str):
            # Press and release a character key
            keyboard_controller.press(key_to_press)
            time.sleep(press_duration)
            keyboard_controller.release(key_to_press)
            print(f"Key Pressed: {key_to_press}")
        else:
            # Hold and release a modifier key
            keyboard_controller.press(key_to_press)
            time.sleep(press_duration)
            keyboard_controller.release(key_to_press)
            print(f"Key Pressed: {key_to_press.name}")
    except Exception as e:
        print(f"Key press error: {e}")


def get_human_like_delay(min_delay, max_delay):
    """
    Generate a more human-like random delay.
    Uses a weighted distribution favoring mid-range values.
    """
    # Use beta distribution for more natural randomness
    # This creates a bell-curve-like distribution
    random_factor = random.betavariate(2, 2)  # Beta distribution (more natural)
    delay = min_delay + (max_delay - min_delay) * random_factor

    # Occasionally add extra-long pauses (humans get distracted)
    if random.random() < 0.05:  # 5% chance
        delay += random.uniform(2, 5)
        print("  [Taking a brief pause...]")

    return delay


def main_loop():
    """The core simulation loop running on a separate thread."""

    print("=" * 50)
    print("   HUMAN-LIKE ACTIVITY SIMULATOR")
    print("=" * 50)
    print(f"✓ Click interval: {MIN_CLICK_INTERVAL}-{MAX_CLICK_INTERVAL} seconds")
    print(f"✓ Smooth movements: {'Enabled' if MOVEMENT_SMOOTHNESS > 1 else 'Disabled'}")
    print(f"✓ Curved motion: {'Enabled' if MOVEMENT_CURVE else 'Disabled'}")
    print(f"✓ Double-click chance: {DOUBLE_CLICK_CHANCE * 100}%")
    print(f"✓ Stop key: {STOP_KEY.name.upper()}")
    print("=" * 50)
    print("\n--- Simulation Started ---\n")

    # Calculate the average time delay for key presses
    KEY_PRESS_DELAY = 60 * KEY_PRESS_RATE_MINUTES
    last_keypress_time = time.time()

    action_count = 0

    while running:
        action_count += 1

        # 1. Simulate Mouse Action
        print(f"\n[Action #{action_count}]")
        simulate_mouse_action()

        # 2. Check for Key Press Trigger (with human-like randomness)
        time_since_keypress = time.time() - last_keypress_time
        delay_variation = random.uniform(-KEY_PRESS_DELAY * 0.3, KEY_PRESS_DELAY * 0.3)

        if time_since_keypress > (KEY_PRESS_DELAY + delay_variation):
            simulate_keypress()
            last_keypress_time = time.time()

        # 3. Wait for the Next Click with human-like timing
        wait_time = get_human_like_delay(MIN_CLICK_INTERVAL, MAX_CLICK_INTERVAL)
        print(f"  → Waiting {wait_time:.2f} seconds until next action...")
        time.sleep(wait_time)

    print("\n" + "=" * 50)
    print("   Simulation Stopped")
    print(f"   Total actions performed: {action_count}")
    print("=" * 50)


def cleanup_and_exit():
    """Clean up keyboard/mouse controllers before exiting."""
    global running
    running = False
    print("\n🔧 Cleaning up keyboard and mouse controllers...")
    try:
        # Release any potentially stuck keys
        for key in [keyboard.Key.shift, keyboard.Key.ctrl, keyboard.Key.alt]:
            try:
                keyboard_controller.release(key)
            except Exception:
                pass
    except Exception:
        pass


def signal_handler(sig, frame):
    """Handle termination signals gracefully."""
    print(f"\n⚠ Signal {sig} received! Stopping...")
    cleanup_and_exit()
    sys.exit(0)


def on_press(key):
    """Hotkey listener to stop the main loop."""
    global running
    if key == STOP_KEY:
        print(f"\n⚠ Stop key ({STOP_KEY.name.upper()}) detected!")
        print("⚠ Stopping simulation...")
        running = False
        # Stop the listener itself
        return False


# --- Setup and Run ---
if __name__ == "__main__":
    # Register signal handlers for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    print("\n" + "=" * 50)
    print("   INITIALIZING...")
    print("=" * 50)

    # Start the key listener in the background
    listener = keyboard.Listener(on_press=on_press)
    listener.start()

    # Small delay before starting
    time.sleep(1)

    # Start the main loop in the background
    simulation_thread = Thread(target=main_loop)
    simulation_thread.start()

    try:
        # Wait for the main loop and listener to finish
        simulation_thread.join()
        listener.join()
    except KeyboardInterrupt:
        print("\n⚠ Ctrl+C detected! Stopping...")
        running = False
        simulation_thread.join(timeout=2)
        listener.stop()
    finally:
        # Ensure all keys are released on exit
        cleanup_and_exit()
        print("\n✓ Program terminated successfully.\n")
