#include <graphx.h>
#include <keypadc.h>
#include <usbdrvce.h>
#include <string.h>

#define WIDTH 160
#define HEIGHT 120

uint16_t frame[WIDTH * HEIGHT];

int main(void) {
    gfx_Begin();

    usb_Init();

    while (!os_GetCSC()) {

        // Receive frame data
        usb_HandleEvents();

        // Example:
        // usb_Receive(frame, sizeof(frame));

        // Draw pixels fast
        gfx_BlitBuffer();

        memcpy(gfx_vram, frame, sizeof(frame));
    }

    usb_Cleanup();
    gfx_End();

    return 0;
}
