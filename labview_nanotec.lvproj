<?xml version='1.0' encoding='UTF-8'?>
<Project Type="Project" LVVersion="25008000">
	<Property Name="NI.LV.All.SaveVersion" Type="Str">25.0</Property>
	<Property Name="NI.LV.All.SourceOnly" Type="Bool">true</Property>
	<Item Name="My Computer" Type="My Computer">
		<Property Name="server.app.propertiesEnabled" Type="Bool">true</Property>
		<Property Name="server.control.propertiesEnabled" Type="Bool">true</Property>
		<Property Name="server.tcp.enabled" Type="Bool">false</Property>
		<Property Name="server.tcp.port" Type="Int">0</Property>
		<Property Name="server.tcp.serviceName" Type="Str">My Computer/VI Server</Property>
		<Property Name="server.tcp.serviceName.default" Type="Str">My Computer/VI Server</Property>
		<Property Name="server.vi.callsEnabled" Type="Bool">true</Property>
		<Property Name="server.vi.propertiesEnabled" Type="Bool">true</Property>
		<Property Name="specify.custom.address" Type="Bool">false</Property>
		<Item Name="subVI" Type="Folder">
			<Item Name="FFTs.vi" Type="VI" URL="../data_processing/FFTs.vi"/>
			<Item Name="Init_Daqmx.vi" Type="VI" URL="../Init_Daqmx.vi"/>
			<Item Name="Init_pyMotor.vi" Type="VI" URL="../Init_pyMotor.vi"/>
			<Item Name="Init_TDMS.vi" Type="VI" URL="../Init_TDMS.vi"/>
			<Item Name="Init_TDMS_2.vi" Type="VI" URL="../Init_TDMS_2.vi"/>
			<Item Name="Read.vi" Type="VI" URL="../Read.vi"/>
			<Item Name="Read_motor_velocity.vi" Type="VI" URL="../Read_motor_velocity.vi"/>
			<Item Name="Read_motor_velocity2.vi" Type="VI" URL="../Read_motor_velocity2.vi"/>
			<Item Name="Run_motor_conditional.vi" Type="VI" URL="../Run_motor_conditional.vi"/>
			<Item Name="save_conditional.vi" Type="VI" URL="../save_conditional.vi"/>
			<Item Name="Save_TDMS.vi" Type="VI" URL="../Save_TDMS.vi"/>
			<Item Name="Start_pyMotor.vi" Type="VI" URL="../Start_pyMotor.vi"/>
			<Item Name="Start_VCPMotor.vi" Type="VI" URL="../Start_VCPMotor.vi"/>
			<Item Name="Stop_pyMotor.vi" Type="VI" URL="../Stop_pyMotor.vi"/>
			<Item Name="Stop_TDMS_Motor.vi" Type="VI" URL="../Stop_TDMS_Motor.vi"/>
			<Item Name="Stop_VCPMotor.vi" Type="VI" URL="../Stop_VCPMotor.vi"/>
			<Item Name="VCP-Demo.vi" Type="VI" URL="../VCP-Demo.vi"/>
			<Item Name="VCP_nanotec.vi" Type="VI" URL="../VCP_nanotec.vi"/>
			<Item Name="WaitConsumerLoopFinish.vi" Type="VI" URL="../WaitConsumerLoopFinish.vi"/>
			<Item Name="Write.vi" Type="VI" URL="../Write.vi"/>
		</Item>
		<Item Name="type def" Type="Folder">
			<Item Name="data cluster type.ctl" Type="VI" URL="../data cluster type.ctl"/>
			<Item Name="global cluster type.ctl" Type="VI" URL="../global cluster type.ctl"/>
			<Item Name="TDMS cluster type.ctl" Type="VI" URL="../TDMS cluster type.ctl"/>
		</Item>
		<Item Name="Add_timeArray_inTDMS.vi" Type="VI" URL="../Add_timeArray_inTDMS.vi"/>
		<Item Name="calc_rollover_freq.vi" Type="VI" URL="../calc_rollover_freq.vi"/>
		<Item Name="characteristic_rollingbearing.ctl" Type="VI" URL="../characteristic_rollingbearing.ctl"/>
		<Item Name="data2plot.vi" Type="VI" URL="../data2plot.vi"/>
		<Item Name="FFT.vi" Type="VI" URL="../data_processing/FFT.vi"/>
		<Item Name="FFT_2.vi" Type="VI" URL="../../../Documents/Seafile/Mi Biblioteca/Thesis/MEGT/git/Nanotec_NVH/data_processing/FFT_2.vi"/>
		<Item Name="labview_run10seconds.vi" Type="VI" URL="../labview_run10seconds.vi"/>
		<Item Name="labview_start_stop.vi" Type="VI" URL="../labview_start_stop.vi"/>
		<Item Name="labview_start_stop_2.vi" Type="VI" URL="../labview_start_stop_2.vi"/>
		<Item Name="labview_start_stop_3.vi" Type="VI" URL="../labview_start_stop_3.vi"/>
		<Item Name="labview_start_stop_4.vi" Type="VI" URL="../labview_start_stop_4.vi"/>
		<Item Name="Messprogramm-2025-06-03_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-06-03_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-07-15_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-07-15_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-07-17_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-07-17_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-07-18_KleinNVH2.vi" Type="VI" URL="../Messprogramm-2025-07-18_KleinNVH2.vi"/>
		<Item Name="Messprogramm-2025-07-21_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-07-21_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-07-22_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-07-22_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-07-23_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-07-23_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-07-28_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-07-28_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-07-30_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-07-30_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-08-09_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-08-09_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-08-19_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-08-19_KleinNVH.vi"/>
		<Item Name="Messprogramm-2025-08-20_KleinNVH.vi" Type="VI" URL="../Messprogramm-2025-08-20_KleinNVH.vi"/>
		<Item Name="NewSpeed_VCPMotor.vi" Type="VI" URL="../NewSpeed_VCPMotor.vi"/>
		<Item Name="Process_saved_TDMS.vi" Type="VI" URL="../Process_saved_TDMS.vi"/>
		<Item Name="safety_check.vi" Type="VI" URL="../safety_check.vi"/>
		<Item Name="time_counter_funct.vi" Type="VI" URL="../time_counter_funct.vi"/>
		<Item Name="Dependencies" Type="Dependencies"/>
		<Item Name="Build Specifications" Type="Build"/>
	</Item>
</Project>
