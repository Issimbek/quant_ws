cmake_minimum_required(VERSION 3.5)
project(moveit_pnp_server)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_action REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(tf2_geometry_msgs REQUIRED)

# MoveIt2
find_package(moveit_ros_planning_interface REQUIRED)
find_package(moveit_core REQUIRED)
find_package(moveit_visual_tools REQUIRED)
find_package(interactive_markers REQUIRED)
find_package(rviz_visual_tools REQUIRED)

# Action generation
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "action/MotionPlan.action"
  DEPENDENCIES geometry_msgs
)

#add_executable(moveit_publish_scene_from_text src/moveit_publish_scene_from_text.cpp)
#ament_target_dependencies(moveit_publish_scene_from_text
  #rclcpp
  #rclcpp_action
  #std_msgs
  #geometry_msgs
  #tf2_ros
  #tf2_geometry_msgs
  #moveit_ros_planning_interface
  #moveit_core
  #moveit_visual_tools
  #interactive_markers
#)

#install(TARGETS moveit_publish_scene_from_text
  #DESTINATION lib/${PROJECT_NAME}
#)

ament_package()
