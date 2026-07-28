import pickle
import yaml
import json
import xml.etree.ElementTree as ET
from flask import Flask, request

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize():
    data = request.data
    obj = pickle.loads(data)
    return str(obj)

@app.route('/yaml-load', methods=['POST'])
def yaml_load():
    data = request.data.decode()
    result = yaml.load(data)
    return str(result)

@app.route('/eval-expr', methods=['POST'])
def eval_expr():
    expr = request.json.get('expression')
    result = eval(expr)
    return str(result)

@app.route('/exec-code', methods=['POST'])
def exec_code():
    code = request.json.get('code')
    exec(code)
    return 'Executed'

@app.route('/xml-parse', methods=['POST'])
def xml_parse():
    xml_data = request.data
    root = ET.fromstring(xml_data)
    return ET.tostring(root).decode()
