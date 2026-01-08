FROM ros:noetic-ros-base-focal

ARG DEBIAN_FRONTEND=noninteractive

ENV ROS_DOCKER_WS=/catkin_ws
RUN apt update

RUN rosdep update

RUN apt install -y python3-catkin-tools
RUN mkdir -p ${ROS_DOCKER_WS}
WORKDIR ${ROS_DOCKER_WS}
COPY . ${ROS_DOCKER_WS}

RUN rosdep install --rosdistro $ROS_DISTRO --ignore-src --from-paths src -y
