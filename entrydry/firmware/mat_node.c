#include <stdint.h>
/* Hardware SDK integration intentionally omitted; target ADC + BLE publication require board validation. */
int mat_node_sample(uint16_t adc_raw, uint16_t adc_max, float *relative) {
 if (!relative || adc_max == 0 || adc_raw > adc_max) return -1;
 *relative=(float)adc_raw/(float)adc_max;
 return 0;
}
