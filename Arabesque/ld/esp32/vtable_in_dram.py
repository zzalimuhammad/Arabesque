Import("env")

import os.path

env.Prepend(
    LIBPATH=[
        os.path.join("$PROJECT_DIR","Arabesque","ld","$BOARD_MCU","$PIOENV")
    ]
)
