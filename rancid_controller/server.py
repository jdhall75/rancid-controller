from concurrent import futures 
import rancid_controller_pb2 as rc
from rancid_controller_pb2 import CreateGroupRequest
import rancid_controller_pb2_grpc

class RancidControllerServicer(rancid_controller_pb2_grpc.RancidControllerServicer):
   """Provides methods to implement functionality for RancidController."""
   def CreateGroup(self, request: rc.CreateGroupRequest, context):
       """Create RANCID group"""
       # lots of logic
       return rc.CreateGroupResponse(name=request.name, success=True, error="")

   def GetGroup(self, request:rc.GetGroupRequest, context):
       """Get RANCID group and routers in group"""
       # logic logic logic
       return rc.GetGroupResponse(name=request.name,
       routers=[rc.Router(name="router1",rancid_type="ccf-juniper", state="up")])
