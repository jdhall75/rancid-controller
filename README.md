#Rancid Controller
gRPC server that manages RANCiD groups and routers

Compile the protos into their gRPC components
```bash
python -m grpc_tools.protoc -I protos --python_out rancid_controller/ \
    --grpc_python_out rancid_controller/ protos/rancid_controller.proto \
    --pyi_out rancid_controller/
```
