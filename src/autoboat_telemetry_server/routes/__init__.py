"""
Module containing the routes for the AutoBoat telemetry server.

Autopilot Routes:
- `/autopilot_parameters/test`: Test route for autopilot parameters.
- `/autopilot_parameters/get/<int:instance_id>`: Get the current autopilot parameters.
- `/autopilot_parameters/get_new/<int:instance_id>`: Get the latest autopilot parameters if they haven't been seen yet.
- `/autopilot_parameters/get_default/<int:instance_id>`: Get the default autopilot parameters.
- `/autopilot_parameters/get_hash/<int:instance_id>`: Get the current autopilot configuration hash.
- `/autopilot_parameters/get_config/<config_hash>`: Get the autopilot configuration for a specific configuration hash.
- `/autopilot_parameters/get_hash_description/<config_hash>`: Get the description for a specific configuration hash.
- `/autopilot_parameters/get_all_hashes`: Get all stored autopilot configuration hashes.
- `/autopilot_parameters/get_hash_exists/<config_hash>`: Check if a specific configuration hash exists.
- `/autopilot_parameters/set/<int:instance_id>`: Set the autopilot parameters from the request data.
- `autopilot_parameters/update_existing_parameter/<int:instance_id>/<parameter_key>`: Update an existing autopilot parameter with a new value from the request data.
- `/autopilot_parameters/set_default/<int:instance_id>`: Set the default autopilot parameters from the request data.
- `/autopilot_parameters/set_hash_description/<config_hash>/<description>`: Set the description for a specific configuration hash.
- `/autopilot_parameters/set_default_from_hash/<int:instance_id>/<config_hash>`: Set the default autopilot parameters using a stored configuration hash.
- `/autopilot_parameters/create_config`: Create a new autopilot configuration from the request data.
- `/autopilot_parameters/delete_config/<config_hash>`: Delete a stored autopilot configuration hash.

Boat Status Routes:
- `/boat_status/test`: Test route for boat status.
- `/boat_status/get/<int:instance_id>`: Get the current boat status.
- `/boat_status/get_new/<int:instance_id>`: Get the latest boat status if it hasn't been seen yet.
- `/boat_status/get_image/<int:instance_id>`: Get the camera data for the boat status of a specific instance.
- `/boat_status/set/<int:instance_id>`: Set the boat status from the request data.
- `/boat_status/set_fast/<int:instance_id>`: Set the boat status using a list of values corresponding to the boat status mapping for the instance.
- `/boat_status/set_image/<int:instance_id>`: Set the camera data for the boat status of a specific instance.
- `/boat_status/set_mapping/<int:instance_id>`: Set the boat status mapping for an instance using a list of keys corresponding to the boat status mapping for the instance.

Waypoint Routes:
- `/waypoints/test`: Test route for waypoints.
- `/waypoints/get/<int:instance_id>`: Get the current waypoints.
- `/waypoints/get_new/<int:instance_id>`: Get the current waypoints if they haven't been seen yet.
- `/waypoints/is_empty/<int:instance_id>`: Check if the current waypoints are empty.
- `/waypoints/set/<int:instance_id>`: Set the waypoints from the request data.

Obstacle Routes:
- `/obstacles/test`: Test route for obstacles.
- `/obstacles/get/<int:instance_id>`: Get the stored obstacle GeoJSON document.
- `/obstacles/get_new/<int:instance_id>`: Get the obstacle GeoJSON document (node de-dupes client side).
- `/obstacles/set/<int:instance_id>`: Set the obstacle GeoJSON document from the request data (double-encoded).

Planned Path Routes:
- `/path/test`: Test route for the planned path.
- `/path/get/<int:instance_id>`: Get the stored obstacle-avoiding planned path.
- `/path/get_new/<int:instance_id>`: Get the stored planned path (pure read; no new flag).
- `/path/set/<int:instance_id>`: Set the planned path from the request data (raw list of [lat, lon]).

Instance Manager Routes:
- `/instance_manager/test`: Test route for instance management.
- `/instance_manager/create`: Create a new telemetry instance.
- `/instance_manager/delete/<int:instance_id>`: Delete a telemetry instance by its ID.
- `/instance_manager/delete_all`: Delete all telemetry instances.
- `/instance_manager/clean_instances`: Remove all telemetry instances which haven't been marked for keeping.
- `/instance_manager/set_user/<int:instance_id>/<user_name>`: Set the user of a telemetry instance.
- `/instance_manager/get_user/<int:instance_id>`: Get the user of a telemetry instance.
- `/instance_manager/set_name/<int:instance_id>/<instance_name>`: Set the name of a telemetry instance.
- `/instance_manager/get_name/<int:instance_id>`: Get the name of a telemetry instance.
- `/instance_manager/set_diagnostic_message/<int:instance_id>`: Set the diagnostic message for a telemetry instance.
- `/instance_manager/get_diagnostic_message/<int:instance_id>`: Get the diagnostic message for a telemetry instance.
- `/instance_manager/get_id/<instance_name>`: Get the ID of a telemetry instance by its name.
- `/instance_manager/get_instance_info/<int:instance_id>`: Get detailed information about a telemetry instance.
- `/instance_manager/get_all_instance_info`: Get detailed information about all telemetry instances.
- `/instance_manager/get_ids`: Return all telemetry instance IDs.

Image Manager Routes:
- `/image_manager/test`: Test route for image management.
- `/image_manager/get/<image_uuid>`: Get the raw image bytes for a UUID.
- `/image_manager/get_info/<image_uuid>`: Get metadata for a UUID (no binary payload).
- `/image_manager/get_all`: Get metadata for all stored images.
- `/image_manager/upload`: Store a new image (multipart/form-data file or raw body) and return its UUID.
- `/image_manager/delete/<image_uuid>`: Delete a stored image by UUID.
- `/image_manager/delete_all`: Delete all stored images.
"""  # noqa: E501

__all__ = [
    "AutopilotParametersEndpoint",
    "BoatStatusEndpoint",
    "ImageManagerEndpoint",
    "InstanceManagerEndpoint",
    "ObstaclesEndpoint",
    "PlannedPathEndpoint",
    "WaypointEndpoint",
]

from .autopilot_parameters import AutopilotParametersEndpoint
from .boat_status import BoatStatusEndpoint
from .image_manager import ImageManagerEndpoint
from .instance_manager import InstanceManagerEndpoint
from .obstacles import ObstaclesEndpoint
from .planned_path import PlannedPathEndpoint
from .waypoints import WaypointEndpoint
