from rest_framework import serializers
from praise_wall_app.models import Team, Person, Praise

class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = ['id', 'name', 'active', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class PersonSerializer(serializers.ModelSerializer):
    team_name = serializers.CharField(source='team.name', read_only=True)
    praises_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Person
        fields = ['id', 'name', 'position', 'avatar_url', 'team', 'team_name', 'praises_count', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
        
    def get_praises_count(self, obj):
        return obj.praises.count()


class PraiseSerializer(serializers.ModelSerializer):
    person_name = serializers.CharField(source='person.name', read_only=True)
    
    class Meta:
        model = Praise
        fields = ['id', 'author_name', 'person', 'person_name', 'text', 'created_at']
        read_only_fields = ['created_at']