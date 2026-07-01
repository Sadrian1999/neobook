from jupyter_client.manager import start_new_kernel

km, kc = start_new_kernel(kernel_name="python3")

try:
    while True:
        prompt = input("🟢 prompt (NeoBook >) ")
        kc.wait_for_ready(timeout=10)

        msg_id = kc.execute(prompt)

        while True:
            msg = kc.get_iopub_msg(timeout=5)

            if msg["parent_header"].get("msg_id") != msg_id:
                continue

            msg_type = msg["header"]["msg_type"]
            content = msg["content"]

            if msg_type == "stream":
                print(msg_type)
                print("⚪ stdout\n", content["text"], end="")

            elif msg_type == "execute_result":
                print(content)
                print("🔵 execute_result\n", content["data"]["text/plain"])

            elif msg_type == "error":
                print("🔴 error")
                print("\n".join(content["traceback"]))

            elif msg_type == "status" and content["execution_state"] == "idle":
                break

finally:
    kc.stop_channels()
    km.shutdown_kernel()
