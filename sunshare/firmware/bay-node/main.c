/* ESP-IDF integration required: optocoupler VBUS inputs are presence only;
 * construct protocol v1 bay frame and repeat BLE advertisements every 15 s. */
#define USB_A_PRESENT_GPIO 4
#define USB_B_PRESENT_GPIO 5
#define STATUS_LED_GPIO 8
#define SERVICE_BUTTON_GPIO 9
int main(void) { (void)USB_A_PRESENT_GPIO; (void)USB_B_PRESENT_GPIO; (void)STATUS_LED_GPIO; (void)SERVICE_BUTTON_GPIO; return 0; }
