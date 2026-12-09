MODULE CameraComm
    ! Standalone communication example; contains no robot motion or I/O writes.
    ! Validate with the target RobotWare version before integration.
    CONST string camHost := "192.168.3.66";
    CONST num camPort := 8192;
    CONST num camTimeout := 2;
    LOCAL VAR socketdev camSocket;

    LOCAL PROC CamClose()
        SocketClose camSocket;
    ERROR
        ! Cleanup must not replace the result of the original operation.
        RETURN;
    ENDPROC

    PROC CameraCheck(VAR string result)
        VAR string frame := "";
        result := "e";
        CamClose;
        SocketCreate camSocket;
        SocketConnect camSocket,camHost,camPort\Time:=camTimeout;
        SocketSend camSocket\Str:="k";
        SocketReceive camSocket\Str:=frame\ReadNoOfBytes:=4\Time:=camTimeout;
        CamClose;

        IF frame="b;1;" THEN
            result := "b";
        ELSEIF frame="w;1;" THEN
            result := "w";
        ELSEIF frame="b;0;" OR frame="w;0;" THEN
            result := "n";
        ELSE
            result := "e";
            TPWrite "Unexpected camera frame";
        ENDIF
    ERROR
        CamClose;
        result := "e";
        TPWrite "Camera socket error";
        RETURN;
    ENDPROC
ENDMODULE
