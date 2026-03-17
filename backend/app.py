from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend is running!"

@app.route("/run", methods=["POST"])
def run_code():

    code = request.json["code"]

    # save code
    with open("program.c", "w") as f:
        f.write(code)

    # compile
    compile_process = subprocess.run(
        ["gcc", "program.c", "-o", "program"],
        capture_output=True,
        text=True
    )

    if compile_process.returncode != 0:
        return jsonify({"output": compile_process.stderr})

    # run compiled program
    run_process = subprocess.run(
        ["program.exe"],
        capture_output=True,
        text=True
    )

    return jsonify({"output": run_process.stdout})


if __name__ == "__main__":
    app.run(debug=True)