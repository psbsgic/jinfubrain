if [ "$#" -ne 2 ]
then
    echo "trans <language> <destination>"
    exit
else
    lang=$1
    dest=$2
    trubar --conf $lang/trubar-config.yaml translate -s ../jinfubrain -d $dest/jinfubrain --static $lang/static $lang/msgs.jaml
    trubar --conf $lang/tests-config.yaml translate -s ../jinfubrain -d $dest/jinfubrain $lang/tests-msgs.jaml
fi
