import os
import sys

"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"

    pip install <package> -t .

"""

GetParams = GetParams # type: ignore
SetVar = SetVar # type: ignore
PrintException = PrintException # type: ignore


MODULE_NAME = "EmailGPT"

base_path = tmp_global_obj["basepath"] # type: ignore
module_path = os.path.join(base_path, "modules", MODULE_NAME)
module_libs_path = os.path.join(module_path, "libs")

if module_libs_path not in sys.path:
    sys.path.append(module_libs_path)

SESSION_DEFAULT = "default"
global mod_emailgpt_session

try:
    if not mod_emailgpt_session: # type: ignore
        mod_emailgpt_session = None
except NameError:
    mod_emailgpt_session = None

def to_seconds(timeout_value, default):
    timeout = default
    if timeout_value not in (None, ""):
        try:
            timeout = float(timeout_value)
        except ValueError:
            raise Exception("The timeout must be a number in seconds")
        if timeout_value <= 0:
            raise Exception("The Timeout must be greater than 0")

    return timeout

try:
    from EmailGPT import EmailGPT
    from gpt_consts import URL, DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT, GET_READ_TIMEOUT # type: ignore

    module = GetParams("module")  # Get command executed
    session = GetParams("session")  # Get Session name
    result = GetParams("result")  # Get variable name where save results

    if not session:
        session = SESSION_DEFAULT

    if module == "connect":
        api_key = GetParams("api_key")
        url = GetParams("url")
        connect_timeout = GetParams("connect_timeout") or ""
        read_timeout = GetParams("read_timeout") or ""

        if url not in URL.keys():
            SetVar(result, False)
            raise ValueError("The URL provided does not correspond to a valid EmailGPT Server. Please check the URL and try again.")

        if api_key:
            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(read_timeout, DEFAULT_READ_TIMEOUT))
            mod_emailgpt_session = EmailGPT(api_key, url)
            isConnected = mod_emailgpt_session.connect(timeout=timeout)

            SetVar(result, isConnected)

            if not isConnected:
                raise ValueError("The connection could not be established. Please check the API Key or Server URL and try again.")
        else:
            SetVar(result, False)
            raise ValueError("Api Key is required")

    if module == "get_tasks_list":
        connect_timeout = GetParams("connect_timeout") or ""
        get_read_timeout = GetParams("get_read_timeout") or ""

        timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))
        uuids = mod_emailgpt_session.get_tasks_list(timeout=timeout)

        SetVar(result, uuids)

    if module == "get_task_results":
        task_uuid = GetParams("task_id")
        connect_timeout = GetParams("connect_timeout") or ""
        get_read_timeout = GetParams("get_read_timeout") or ""

        if task_uuid:
            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))
            task = mod_emailgpt_session.get_task_results(task_uuid, timeout=timeout)

            SetVar(result, task)

        else:
            raise ValueError("Id is required")


except Exception as e:
    result = GetParams("result")
    import traceback

    traceback.print_exc()
    SetVar(result, False)
    PrintException()
    raise e
