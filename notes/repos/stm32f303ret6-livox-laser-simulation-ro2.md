# Livox lidar plugin for Gazebo Classic and ROS 2 (Mid-40, Mid-70, Mid-360)

<!-- source: https://github.com/stm32f303ret6/livox_laser_simulation_RO2 -->
<!-- section: autonomy/simulation -->
<!-- about: Known problems and fixes from the issue threads of stm32f303ret6/livox_laser_simulation_RO2. -->

Gazebo Classic plugin that simulates Livox lidars such as Mid-40, Mid-70 and Mid-360; tested on ROS 2 Foxy and Humble. Publishes CustomMsg and PointCloud2, so FAST-LIO can run on simulated data. Port of Livox-SDK's plugin; needs livox_ros_driver2.

[Repository](https://github.com/stm32f303ret6/livox_laser_simulation_RO2) · C++ · license: MIT · last change 2023-10-19

## Known problems and fixes

- **PointCloud2 output has every point twice: 10000 rays give width = 20000** In src/livox_points_plugin.cpp, about lines 185-194, the same point is added by two identical clouds.emplace_back() blocks. The reporter's fix is to delete the second block. The owner asked for a PR; no merge is shown, so check your copy. ([issue 15](https://github.com/stm32f303ret6/livox_laser_simulation_RO2/issues/15))
- **gzserver aborts on Foxy: 'File already exists in database: google/protobuf/any.proto', no mid360 topic** The reporter solved it by uninstalling protobuf and then installing it again. No versions or exact commands were given in the text. ([issue 3](https://github.com/stm32f303ret6/livox_laser_simulation_RO2/issues/3))
- **Mid-360 topic publishes data but the point cloud cannot be visualized** Change the sensor name from name="livox_mid360" to name="livox_mid360_1". In the reporter's xacro this is the same name as the link in the gazebo reference tag. Reported as fixed. ([issue 2](https://github.com/stm32f303ret6/livox_laser_simulation_RO2/issues/2))
- **Does the plugin work with ROS 2 Jazzy and the new Gazebo (Harmonic, Ionic)?** No port is shown in the thread; the owner does not use Jazzy and welcomes a merge request. For new Gazebo versions the owner suggests trying RobotecAI/RGLGazeboPlugin, which supports Livox lidars and needs a CUDA GPU. ([issue 5](https://github.com/stm32f303ret6/livox_laser_simulation_RO2/issues/5))
- **Simulated cloud is plain white in RViz. Can it show intensity?** A reply says Gazebo does not simulate intensity, so there is none to show. The main question in the thread, getting FAST-LIO to build a map from the simulated Mid-360, was not solved. ([issue 6](https://github.com/stm32f303ret6/livox_laser_simulation_RO2/issues/6))
- **Simulated point cloud has no intensity, ring or timestamp data** Two users report that the cloud carries only x, y and z. No fix or owner reply in the thread, so plan for this if your SLAM or filter code needs those fields. ([issue 11](https://github.com/stm32f303ret6/livox_laser_simulation_RO2/issues/11))
- **How do you launch the package? There is no executable or launch file** It is a Gazebo sensor plugin, so it needs a robot model to carry the sensor. The owner points to the usage section of the README. ([issue 1](https://github.com/stm32f303ret6/livox_laser_simulation_RO2/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
