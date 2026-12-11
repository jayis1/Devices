#include "../common/event.h"
#ifdef ESP_PLATFORM
#include <stdbool.h>
#include "driver/gpio.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#define CHECKED_GPIO GPIO_NUM_9
#define ATTENTION_GPIO GPIO_NUM_10
#define LED_GPIO GPIO_NUM_8
void app_main(void) {
    gpio_config_t in = {.pin_bit_mask=(1ULL<<CHECKED_GPIO)|(1ULL<<ATTENTION_GPIO), .mode=GPIO_MODE_INPUT, .pull_up_en=1};
    gpio_config(&in);
    gpio_config_t out = {.pin_bit_mask=1ULL<<LED_GPIO, .mode=GPIO_MODE_OUTPUT};
    gpio_config(&out);
    for (;;) {
        bool event = gpio_get_level(CHECKED_GPIO)==0 || gpio_get_level(ATTENTION_GPIO)==0;
        gpio_set_level(LED_GPIO, event);
        vTaskDelay(pdMS_TO_TICKS(40));
    }
}
#endif
