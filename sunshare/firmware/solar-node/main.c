/* ESP-IDF integration required: sample protected divider ADC inputs, range-check,
 * construct protocol v1 solar frame, and BLE-advertise every 15 s. */
#include <stdint.h>
#define PANEL_ADC_GPIO 0
#define BATTERY_ADC_GPIO 4
#define STATUS_LED_GPIO 8
#define SERVICE_BUTTON_GPIO 9
int main(void) { (void)PANEL_ADC_GPIO; (void)BATTERY_ADC_GPIO; (void)STATUS_LED_GPIO; (void)SERVICE_BUTTON_GPIO; return 0; }
