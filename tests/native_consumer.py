from pcc_js import floorNumber,numberRadixText,utf16Length
def main():
    from pcc_js._support import _Cell as LocalCell
    from pcc_js._support import _Cell as SharedCell
    assert LocalCell is SharedCell
    assert floorNumber(-1.8)==-2.0
    assert numberRadixText(0.125,2)=="0.001"
    assert utf16Length("A😀Z")==4
    print("PCC_STANDARD_WHEEL_OK")
main()
