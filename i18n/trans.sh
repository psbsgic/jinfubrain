if [ "$#" -ne 1 ]
then
    echo "trans <destination>"
    exit
else
    dest=$1
    trubar --conf trubar-config.yaml translate -s ../jinfubrain -d $dest/jinfubrain msgs.jaml
fi
